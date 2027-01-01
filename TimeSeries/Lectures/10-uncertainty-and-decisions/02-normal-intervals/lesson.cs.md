# 10.2 Intervals from normal errors

**Question.** Can an interval come from one number, the standard deviation of the errors?

**You need:** 10.1, 7.7. **You get:** forecast plus or minus z sigma.

## The idea

If the errors are normal with mean zero and standard deviation $\sigma$, then

$$\hat y \pm z\,\sigma \quad\text{contains the outcome with probability}\quad P(|Z|\le z) \tag{1}$$

| Level | 50 % | 80 % | 90 % | 95 % | 99 % |
|---|---|---|---|---|---|
| $z$ | 0.67 | 1.28 | 1.64 | 1.96 | 2.58 |

Three assumptions hide inside: errors **centred** on zero, of **constant** spread, and **normal**. Check them on the errors before trusting the interval (7.7).

## The picture

Histogram of the one-step errors of the seasonal naive forecast, with the normal density of the same spread.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("energy.csv", 1);
double[] errors = Enumerable.Range(365, y.Length - 365).Select(t => y[t] - y[t - 7]).ToArray();
double sd = Math.Sqrt(errors.Average(e => e * e));
double[] centres = Arange(21).Map(i => -60 + i * 6);
double[] share = centres.Map(c => errors.Count(e => e >= c - 3 && e < c + 3) / (errors.Length * 6.0));
NewFigure(9, 4.2); Bar(centres, share, color: Blue, width: 5); Plot(centres, centres.Map(c => Math.Exp(-c * c / (2 * sd * sd)) / (sd * Math.Sqrt(2 * Math.PI))), Orange, 2); XLabel("error, kWh"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Normal<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("energy.csv", 1);
    T sum = T.Zero;
    for (int t = 365; t < y.Length; t++) sum += (y[t] - y[t - 7]) * (y[t] - y[t - 7]);
    T sd = T.Sqrt(sum / T.CreateChecked(y.Length - 365));
    foreach (var level in new[] { "0.8", "0.95" })
    {
        T z = Intervals.NormalHalfWidth(T.Parse(level, CultureInfo.InvariantCulture));
        Console.WriteLine($"{typeof(T).Name,-9} {level}: z = {double.CreateChecked(z):0.000}, half width {double.CreateChecked(z * sd):0.0} kWh");
    }
}
Normal<double>(); Normal<Decimal64>();
```

```text
Double    0.8: z = 1.282, half width 28.9 kWh
Double    0.95: z = 1.960, half width 44.3 kWh
Decimal64 0.8: z = 1.282, half width 28.9 kWh
Decimal64 0.95: z = 1.960, half width 44.3 kWh
```

## Check

Does the share inside match the level?

```ndsharp
foreach (double level in new[] { 0.5, 0.8, 0.95 })
{
    double z = Intervals.NormalHalfWidth(level);
    double inside = errors.Count(e => Math.Abs(e) <= z * sd) / (double)errors.Length;
    Console.WriteLine($"level {level:P0}: inside {inside:P0}");
    Check(Abs(inside - level) < 0.07, "close to the level");
}
```

```text
level 50 %: inside 49 %
level 80 %: inside 79 %
level 95 %: inside 96 %
```

### Answer

Yes, when the assumptions hold. With half widths of 28.9 kWh (80 %) and 44.3 kWh (95 %) the shares inside are 79 % and 96 %, and 49 % for the 50 % interval. The computation gives the same numbers in `double` and `Decimal64`.

## Limits

The spread here was measured on the same errors that are counted. With a skewed or heavy tailed error distribution the far levels are the ones that fail.

## Exercises

1. Which $z$ for a 99 % interval?
2. What if the errors have a mean of 5?

### Solutions

1. 2.58.
2. The intervals are off centre: correct the bias first.

## Summary

- Forecast ± z σ.
- Check centre, spread and shape.
