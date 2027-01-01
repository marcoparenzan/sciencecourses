# 2.4 MAE and RMSE

**Question.** Two forecasts have the same average error. Can one still be clearly worse?

**You need:** 1.7. **You get:** the two everyday error measures and how they differ.

## The idea

With errors $e_t = y_t - \hat y_t$:

$$\mathrm{MAE} = \frac1n\sum|e_t| \qquad \mathrm{RMSE} = \sqrt{\frac1n\sum e_t^2} \tag{1}$$

Both are in the units of the data. RMSE squares before averaging, so one error of 10 weighs like a hundred errors of 1. In fact

$$\mathrm{RMSE}^2 = \mathrm{MAE}^2 + \mathrm{Var}(|e|) \tag{2}$$

so $\mathrm{RMSE} \ge \mathrm{MAE}$, with equality only when all errors have the same size. The gap measures how **uneven** they are.

Choose by the consequences. If twice the error costs twice as much, use MAE; if large misses are disproportionately harmful, use RMSE. From 1.7: the first rewards the median, the second the mean.

The sign is lost in both. Report also the **bias**, the average of $e_t$.

## The picture

Two **invented** sets of 20 errors with the same MAE.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] steady = Arange(20).Map(i => (int)i % 2 == 0 ? 2.0 : -2.0);
double[] spiky = Arange(20).Map(i => (int)i == 13 ? 21.0 : (int)i % 2 == 0 ? 1.0 : -1.0);
NewFigure(9, 4.2); Plot(Arange(20), steady, Blue, 1, "o", "steady", 6); Plot(Arange(20), spiky, Orange, 1, "o", "one large miss", 5);
XLabel("forecast number"); YLabel("error"); Legend("upper left"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Report<T>(string name, double[] errors) where T : IFloatingPointIeee754<T>
{
    T[] actual = errors.Select(e => T.CreateChecked(e)).ToArray(), zero = new T[errors.Length];
    Console.WriteLine($"{name,-8} {typeof(T).Name,-9} MAE {Accuracy.Mae<T>(actual, zero)}  RMSE {double.CreateChecked(Accuracy.Rmse<T>(actual, zero)):0.000}  bias {SeriesStatistics.Mean<T>(actual)}");
}
Report<double>("steady", steady); Report<double>("spiky", spiky);
Report<Decimal64>("steady", steady); Report<Decimal64>("spiky", spiky);
```

```text
steady   Double    MAE 2  RMSE 2.000  bias 0
spiky    Double    MAE 2  RMSE 4.796  bias 1.1
steady   Decimal64 MAE 2.00000000000000  RMSE 2.000  bias 0
spiky    Decimal64 MAE 2.00000000000000  RMSE 4.796  bias 1.1
```

## Check

Equation (2) on real forecast errors: seasonal naive on the **simulated** energy series.

```ndsharp
double[] y = Column<double>("energy.csv", 1);
double[] e = y[7..].Map(y[..^7], (a, f) => a - f);
double mae = e.Average(Math.Abs), rmse = Math.Sqrt(e.Average(v => v * v)), spread = e.Average(v => Math.Pow(Math.Abs(v) - mae, 2));
Console.WriteLine($"MAE {mae:0.00}, RMSE {rmse:0.00}, bias {e.Average():0.00}");
Check(Abs(rmse * rmse - mae * mae - spread) < 1e-8, "equation (2)");
```

```text
MAE 17.01, RMSE 21.15, bias 0.63
```

### Answer

Yes. Both invented sets have MAE 2, but RMSE 2.0 against 4.8: the second hides one miss of 21. Which is worse depends on what that miss costs.

## Limits

Both depend on the units: an error of 5 kWh cannot be compared with an error of 5 degrees, or a large building with a small one. Lesson 2.5.

## Exercises

1. For normal errors, what is RMSE divided by MAE?
2. Can a forecast with a large bias have a small MAE?

### Solutions

1. For normal errors with mean zero, $\sqrt{\pi/2}\approx1.25$. Here it is 21.15/17.01 = 1.24.
2. No: the MAE is at least the absolute value of the bias.

## Summary

- MAE weighs errors in proportion, RMSE punishes the large ones.
- Their gap shows how uneven the errors are.
- Report the bias too.
