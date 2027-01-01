# 2.3 The same day last week

**Question.** How do we know that the season is seven days and not five or ten?

**You need:** 2.1. **You get:** the seasonal naive forecast and a way to find the season length.

## The idea

With a season of length $m$ the natural reference repeats the last cycle:

$$\hat y_{T+h} = y_{T+h-m\lceil h/m \rceil} \tag{1}$$

It assumes only that the pattern repeats. Any method claiming to understand a seasonal series must beat it.

The period usually comes from knowledge of what is measured: 7 for daily data shaped by the working week, 24 for hourly data, 12 for monthly. When in doubt, ask the data: try every $m$ and see which one forecasts best. Lag-$m$ autocorrelation (part 3) answers the same question in another way.

A warning on $\hat y = y_{t-m}$: its error is $y_t - y_{t-m}$, which contains **two** noise terms, today's and last cycle's. Averaging several cycles halves that, at the price of adapting later.

## The picture

The **simulated** daily energy use of lesson 2.7: one week against the week before.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("energy.csv", 1), week = Arange(7);
NewFigure(9, 4.2);
Plot(week, y[^14..^7], Gray, 2, "o-", "week before");
Plot(week, y[^7..], Blue, 2, "o-", "last week");
XLabel("day of the week (0 = Monday)"); YLabel("kWh"); Legend("lower left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The mean absolute error of repeating the value $m$ days before, for every $m$ up to 28.

```ndsharp
static T RepeatError<T>(T[] y, int m) where T : IFloatingPointIeee754<T>
{
    T sum = T.Zero;
    for (int t = 28; t < y.Length; t++) sum += T.Abs(y[t] - y[t - m]);
    return sum / T.CreateChecked(y.Length - 28);
}
double[] periods = Arange(28).Map(i => i + 1);
double[] error = periods.Map(m => RepeatError(y, (int)m));
NewFigure(9, 4.2); Bar(periods, error, 0.6, Blue); XLabel("season length m tried"); YLabel("MAE, kWh"); ShowFigure();
foreach (int m in new[] { 1, 6, 7, 14, 28 }) Console.WriteLine($"m = {m,2}: MAE {error[m - 1]:0.0}");
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
m =  1: MAE 48.2
m =  6: MAE 52.5
m =  7: MAE 17.0
m = 14: MAE 18.2
m = 28: MAE 23.2
```

## Check

The library forecast one step ahead is the same rule.

```ndsharp
double next = ReferenceForecasts.SeasonalNaive<double>(y[..^1], 7, 1)[0];
Console.WriteLine($"library {next:0.0}, value seven days before {y[^8]:0.0}");
Check(next == y[^8], "same value");
var d = Column<Decimal64>("energy.csv", 1);
Console.WriteLine($"MAE for m = 7 in Decimal64: {double.CreateChecked(RepeatError(d, 7)):0.0}");
```

```text
library 531.0, value seven days before 531.0
MAE for m = 7 in Decimal64: 17.0
```

### Answer

We try them all. One day back costs 48.2 kWh, six days 52.5, seven days 17.0. Multiples of 7 are nearly as good. The data say seven.

## Limits

One fixed period only. Daily data also have a yearly wave, which this rule follows with a week of delay and no understanding. Holidays move around the calendar and break the pattern.

## Exercises

1. Why are $m=14$ and $m=28$ almost as good as 7 and not better?
2. Forecast with the average of the last four same weekdays. Is the error lower?

### Solutions

```ndsharp
double sum4 = 0;
for (int t = 28; t < y.Length; t++) sum4 += Math.Abs(y[t] - (y[t - 7] + y[t - 14] + y[t - 21] + y[t - 28]) / 4);
Console.WriteLine($"average of four weeks: MAE {sum4 / (y.Length - 28):0.0}");
```

```text
average of four weeks: MAE 16.4
```

1. They also match the weekday, so they are good; but they copy a value two or four weeks old, and the yearly wave has moved in the meantime: 18.2 and 23.2 against 17.0.
2. Yes, slightly: 16.4 against 17.0. The noise of four days averages out, and the price is a pattern that is on average older.

## Summary

- Seasonal naive repeats the last cycle.
- The season length can be read from the errors.
- Averaging cycles trades speed for less noise.
