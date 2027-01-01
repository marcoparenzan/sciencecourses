# 2.2 Mean and drift

**Question.** A series wanders but tends to rise: how much of the rise belongs in the forecast?

**You need:** 2.1. **You get:** two more reference forecasts.

## The idea

The **mean** forecast uses all the past with equal weight, $\hat y_{T+h} = \bar y_T$. It is the constant with the smallest sum of squared errors on the past, and it suits a series that keeps returning to one level.

The **drift** forecast adds to the last value the average step taken so far:

$$\hat y_{T+h} = y_T + h\,\frac{y_T - y_1}{T-1} \tag{1}$$

It is the straight line through the first and the last observation, continued. The numerator of the slope is the sum of all the changes, $\sum_{t=2}^{T}(y_t-y_{t-1}) = y_T-y_1$, so the slope is the mean change. For a walk with drift $d$, $y_t = d + y_{t-1}+e_t$, that is the natural estimate of $d$.

Note what it ignores: every value between the first and the last.

## The picture

A **simulated** walk with a drift of 0.3 per step.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("driftwalk.csv", 1), t = Arange(500);
const int T0 = 400, H = 100;
NewFigure(9, 4.5);
Plot(t, y, Gray, 1, label: "data");
Plot(t[T0..], ReferenceForecasts.Mean<double>(y[..T0], H), Green, 2, label: "mean");
Plot(t[T0..], ReferenceForecasts.Naive<double>(y[..T0], H), Orange, 2, label: "naive");
Plot(t[T0..], ReferenceForecasts.Drift<double>(y[..T0], H), "#8250c4", 2, label: "drift");
Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

One picture is one experiment (2.7). Ten origins, forecasting 20 steps from each.

```ndsharp
static T[] Errors<T>(T[] y) where T : IFloatingPointIeee754<T>
{
    Func<T[], int, T[]>[] methods =
    [
        (p, h) => ReferenceForecasts.Mean<T>(p, h),
        (p, h) => ReferenceForecasts.Naive<T>(p, h),
        (p, h) => ReferenceForecasts.Drift<T>(p, h),
    ];
    return methods.Select(m =>
    {
        var folds = RollingOrigin.Evaluate<T>(y, 300, 20, m, step: 20);
        return folds.Aggregate(T.Zero, (s, f) => s + f.Mae) / T.CreateChecked(folds.Length);
    }).ToArray();
}
var e = Errors(y);
Console.WriteLine($"MAE: mean {e[0]:0.00}, naive {e[1]:0.00}, drift {e[2]:0.00}");
var e32 = Errors(Column<float>("driftwalk.csv", 1));
Console.WriteLine($"in float: mean {e32[0]:0.00}, naive {e32[1]:0.00}, drift {e32[2]:0.00}");
```

```text
MAE: mean 39.34, naive 2.71, drift 2.71
in float: mean 39.34, naive 2.71, drift 2.71
```

## Check

The slope of equation (1) must equal the mean of the changes.

```ndsharp
double slope = (y[^1] - y[0]) / (y.Length - 1), changes = SeriesStatistics.Mean<double>(SeriesStatistics.Difference<double>(y, 1));
Console.WriteLine($"slope {slope:0.0000}, mean change {changes:0.0000}");
Check(Abs(slope - changes) < 1e-12, "same number");
```

```text
slope 0.1806, mean change 0.1806
```

### Answer

On this series, all of it: drift and naive both have a MAE of 2.71 at ten origins, the mean 39.34. The slope is 0.18 per step, so over 20 steps drift adds only a few units, and the noise of the walk is larger than that gain.

## Limits

A drift estimated from the two ends is sensitive to where the series starts and stops. A straight line continued for a long horizon is a strong claim about the future.

## Exercises

1. Why is the mean forecast so poor here?
2. If the series had a level and no trend, which of the three would you keep?

### Solutions

1. The series has left its old values behind: their average is far below the present level.
2. The mean.

## Summary

- Mean: all the past, equal weights.
- Drift: last value plus the average change.
- The right reference depends on what the series does.
