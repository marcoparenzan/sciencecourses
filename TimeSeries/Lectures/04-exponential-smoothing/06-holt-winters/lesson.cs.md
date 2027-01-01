# 4.6 Holt-Winters: adding a season

**Question.** How is a season smoothed while the level and the slope move under it?

**You need:** 4.4, 1.3. **You get:** level, slope and season together.

## The idea

Winters (1960) adds $m$ seasonal states, one per position in the cycle:

$$\ell_t = \alpha\,(y_t - s_{t-m}) + (1-\alpha)(\ell_{t-1}+b_{t-1}) \tag{1}$$
$$b_t = \beta\,(\ell_t-\ell_{t-1}) + (1-\beta)\, b_{t-1} \tag{2}$$
$$s_t = \gamma\,(y_t - \ell_{t-1}-b_{t-1}) + (1-\gamma)\, s_{t-m} \tag{3}$$

The level is smoothed from the **deseasonalised** value, the season from the **detrended** one. The forecast is

$$\hat y_{T+h} = \ell_T + h\, b_T + s_{T+h-m\lceil h/m\rceil} \tag{4}$$

The start needs two full cycles: the slope from the difference of their means, the season from what the first cycle leaves over.

## The picture

**Simulated** monthly values: trend plus an additive season. The last two years are forecast.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("season.csv", 1), t = Arange(144);
var fit = ExponentialSmoothing.HoltWinters<double>(y[..120], 12, 0.3, 0.05, 0.2, 24);
NewFigure(9, 4.5); Plot(t, y, Gray, 1, label: "data"); Plot(t[12..120], fit.Fitted[12..], Blue, 1, label: "one step ahead");
Plot(t[120..], fit.Forecast, Orange, 2, label: "forecast"); Legend("upper left"); XLabel("month"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Judge<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("season.csv", 1), test = v[120..];
    var hw = ExponentialSmoothing.HoltWinters<T>(v.AsSpan(0, 120), 12, T.CreateChecked(0.3), T.CreateChecked(0.05), T.CreateChecked(0.2), 24);
    var naive = ReferenceForecasts.SeasonalNaive<T>(v.AsSpan(0, 120), 12, 24);
    Console.WriteLine($"{typeof(T).Name,-9} MAE over 24 months: Holt-Winters {double.CreateChecked(Accuracy.Mae<T>(test, hw.Forecast)):0.00}, " +
        $"seasonal naive {double.CreateChecked(Accuracy.Mae<T>(test, naive)):0.00}; slope {double.CreateChecked(hw.Trend):0.000}");
}
Judge<double>(); Judge<float>(); Judge<Decimal64>();
```

```text
Double    MAE over 24 months: Holt-Winters 2.55, seasonal naive 11.58; slope 0.579
Single    MAE over 24 months: Holt-Winters 2.55, seasonal naive 11.58; slope 0.579
Decimal64 MAE over 24 months: Holt-Winters 2.55, seasonal naive 11.58; slope 0.579
```

## Check

A line plus a season that sums to zero must be reproduced exactly.

```ndsharp
double[] shape = [-3, 1, 4, -2];
double[] exact = Arange(40).Map(i => 10 + 0.5 * i + shape[(int)i % 4]);
var e = ExponentialSmoothing.HoltWinters<double>(exact, 4, 0.5, 0.3, 0.4, 4);
Check(e.Sse < 1e-18, "no error on an exact series");
Console.WriteLine($"next four: {string.Join(" ", e.Forecast.Select(v => v.ToString("0.0")))}");
```

```text
next four: 27.0 31.5 35.0 29.5
```

### Answer

With a third set of states, one per month. Over 24 months the MAE is 2.55 against 11.58 for the seasonal naive, because the latter ignores the trend and copies the noise of one year.

## Limits

One season only, of fixed length, with a constant amplitude in units. The parameters here were chosen by hand (4.8 estimates them).

## Exercises

1. How many numbers of memory does the method keep for monthly data?
2. What does $\gamma=0$ mean?

### Solutions

1. Level, slope and 12 seasonal values: 14.
2. The season never changes from its first estimate.

## Summary

- Three recursions: level, slope, season.
- Needs two full cycles to start.
