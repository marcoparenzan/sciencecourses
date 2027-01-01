# 4.7 Multiplicative seasons

**Question.** What if the swing of the season grows with the level?

**You need:** 4.6, 1.3. **You get:** Holt-Winters with a season in percent.

## The idea

Replace the differences of 4.6 by **ratios**:

$$\ell_t = \alpha\,\frac{y_t}{s_{t-m}} + (1-\alpha)(\ell_{t-1}+b_{t-1}), \qquad s_t = \gamma\,\frac{y_t}{\ell_{t-1}+b_{t-1}} + (1-\gamma)\, s_{t-m} \tag{1}$$
$$\hat y_{T+h} = (\ell_T + h\, b_T)\; s_{T+h-m\lceil h/m\rceil} \tag{2}$$

Now $s=1.25$ means "25 % above the level". It needs positive values.

The other road is to take logarithms and use the additive method (1.3). The two are close but not equal: the multiplicative method keeps a trend that is linear in $y$, the logarithm one that is linear in $\log y$, that is exponential.

## The picture

The **simulated** monthly series of lesson 1.3. The last two years are forecast three ways.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("monthly.csv", 1), t = Arange(120);
var add = ExponentialSmoothing.HoltWinters<double>(y[..96], 12, 0.3, 0.05, 0.2, 24).Forecast;
var mul = MultiplicativeSmoothing.HoltWinters<double>(y[..96], 12, 0.3, 0.05, 0.2, 24).Forecast;
var log = ExponentialSmoothing.HoltWinters<double>(y[..96].Map(Math.Log), 12, 0.3, 0.05, 0.2, 24).Forecast.Map(Math.Exp);
NewFigure(9, 4.5); Plot(t[60..], y[60..], Gray, 1.5, label: "data"); Plot(t[96..], add, Orange, 2, label: "additive");
Plot(t[96..], mul, Blue, 2, label: "multiplicative"); Plot(t[96..], log, Green, 2, label: "additive on logs"); Legend("upper left"); XLabel("month"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Judge<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("monthly.csv", 1), train = v[..96], test = v[96..];
    T a = T.CreateChecked(0.3), b = T.CreateChecked(0.05), g = T.CreateChecked(0.2);
    var add = ExponentialSmoothing.HoltWinters<T>(train, 12, a, b, g, 24).Forecast;
    var mul = MultiplicativeSmoothing.HoltWinters<T>(train, 12, a, b, g, 24).Forecast;
    var log = ExponentialSmoothing.HoltWinters<T>(train.Select(T.Log).ToArray(), 12, a, b, g, 24).Forecast.Select(T.Exp).ToArray();
    Console.WriteLine($"{typeof(T).Name,-9} MAPE: additive {double.CreateChecked(Accuracy.Mape<T>(test, add)):0.0}, " +
        $"multiplicative {double.CreateChecked(Accuracy.Mape<T>(test, mul)):0.0}, logs {double.CreateChecked(Accuracy.Mape<T>(test, log)):0.0}");
}
Judge<double>(); Judge<Decimal64>();
```

```text
Double    MAPE: additive 8.4, multiplicative 2.6, logs 3.6
Decimal64 MAPE: additive 8.4, multiplicative 2.6, logs 3.6
```

## Check

A constant level times a season must be reproduced exactly.

```ndsharp
double[] shape = [0.8, 1.1, 1.3, 0.8];
var e = MultiplicativeSmoothing.HoltWinters<double>(Arange(40).Map(i => 100 * shape[(int)i % 4]), 4, 0.3, 0.2, 0.1, 4);
Check(e.Sse < 1e-18 && Math.Abs(e.Forecast[2] - 130) < 1e-9, "exact");
Console.WriteLine($"next four: {string.Join(" ", e.Forecast.Select(v => v.ToString("0.0")))}");
```

```text
next four: 80.0 110.0 130.0 80.0
```

### Answer

Use ratios. On the series whose swing grows, the MAPE over two years is 8.4 with an additive season, 2.6 with a multiplicative one and 3.6 with additive smoothing of the logarithm.

## Limits

Values near zero make the ratios explode. With a falling series the linear trend may cross zero far ahead.

## Exercises

1. Why can the multiplicative method not handle a zero?
2. Which of the three assumes that growth is exponential?

### Solutions

1. A zero gives a season index of zero, and later a division by it.
2. The one on logarithms.

## Summary

- A season in percent: ratios instead of differences.
- Logarithms are the other road.
