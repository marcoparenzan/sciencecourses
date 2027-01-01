# 2.5 Percentage and scaled errors

**Question.** How can errors be compared across series of different sizes, including series with zeros?

**You need:** 2.4. **You get:** MAPE, its traps, and MASE.

## The idea

The **percentage** error divides by the observation:

$$\mathrm{MAPE} = \frac{100}{n}\sum \left|\frac{y_t-\hat y_t}{y_t}\right| \tag{1}$$

Easy to explain, and fragile. It is undefined when $y_t = 0$, huge when $y_t$ is near zero, and lopsided: forecasting 0 can never cost more than 100 %, forecasting too high can cost any amount. A method that forecasts low is favoured.

The **scaled** error divides instead by how hard the series is, measured on the training data by the error of the (seasonal) naive forecast:

$$\mathrm{MASE} = \frac{\mathrm{MAE}}{\frac{1}{n-m}\sum_{t=m+1}^{n}|y_t-y_{t-m}|} \tag{2}$$

MASE below 1: better than repeating. It has no units, and zeros do no harm.

## The picture

**Simulated** daily sales of a spare part: many days with none.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("demand.csv", 1);
NewFigure(9, 4.2); Bar(Arange(y.Length), y, 0.9, Gray); XLabel("day"); YLabel("units"); ShowFigure();
Console.WriteLine($"{y.Count(v => v == 0)} days of {y.Length} with no sale, mean {y.Average():0.00}");
```

![Figure 1](lesson.cs_images/cell-004-1.png)

```text
41 days of 200 with no sale, mean 1.60
```

## Compute

Two forecasts for the last 50 days: always zero, and the mean of the first 150.

```ndsharp
static void Report<T>(T[] y) where T : IFloatingPointIeee754<T>
{
    T[] train = y[..150], test = y[150..];
    foreach (var (name, level) in new[] { ("zero", T.Zero), ("mean", SeriesStatistics.Mean<T>(train)) })
    {
        T[] f = Enumerable.Repeat(level, test.Length).ToArray();
        string mape;
        try { mape = double.CreateChecked(Accuracy.Mape<T>(test, f)).ToString("0.0"); }
        catch (ArgumentException) { mape = "undefined"; }
        Console.WriteLine($"{typeof(T).Name,-9} {name}: MAE {double.CreateChecked(Accuracy.Mae<T>(test, f)):0.000}  " +
            $"MAPE {mape}  MASE {double.CreateChecked(Accuracy.Mase<T>(test, f, train, 1)):0.000}");
    }
}
Report(y); Report(Column<Decimal64>("demand.csv", 1));
```

```text
Double    zero: MAE 1.360  MAPE undefined  MASE 1.095
Double    mean: MAE 0.909  MAPE undefined  MASE 0.732
Decimal64 zero: MAE 1.360  MAPE undefined  MASE 1.095
Decimal64 mean: MAE 0.909  MAPE undefined  MASE 0.732
```

Where there are no zeros, MAPE exists and still leans to one side. For one observation of 100:

```ndsharp
foreach (double f in new[] { 50.0, 150.0, 0.0, 300.0 })
    Console.WriteLine($"actual 100, forecast {f,3}: percentage error {Accuracy.Mape<double>([100], [f]):0} %");
```

```text
actual 100, forecast  50: percentage error 50 %
actual 100, forecast 150: percentage error 50 %
actual 100, forecast   0: percentage error 100 %
actual 100, forecast 300: percentage error 200 %
```

## Check

The in-sample naive forecast, scored by (2), has MASE 1 by construction.

```ndsharp
double[] e = Column<double>("energy.csv", 1);
double mase = Accuracy.Mase<double>(e[7..], e[..^7], e, 7);
Console.WriteLine($"seasonal naive scored on its own training data: MASE {mase:0.000}");
Check(Abs(mase - 1) < 1e-9, "one by construction");
```

```text
seasonal naive scored on its own training data: MASE 1.000
```

### Answer

With a scaled error. MAPE cannot even be computed here, 41 days of 200 having no sale. MASE can: 0.732 for the mean level, 1.095 for "always zero", and it means the same on any series.

## Limits

MASE needs a training series that changes: a constant one gives a zero denominator. With mostly zeros, point forecasts are themselves a poor summary; quantiles (part 10) say more.

## Exercises

1. Which forecast wins on MAE here, and is it useful to a warehouse?
2. Why is MASE comparable across series?

### Solutions

1. The mean, 0.909 against 1.360. Neither says when a part is needed; a warehouse wants a quantile of the demand (1.7).
2. It is a ratio of two errors in the same units, both on the same series.

## Summary

- MAPE: avoid with zeros or small values, and remember its lean.
- MASE: error measured against repeating; below 1 is better.
