# 10.7 Conformal intervals

**Question.** The model is a black box with no formula for its uncertainty. What then?

**You need:** 10.6. **You get:** an interval from a calibration set, for any model.

## The idea

**Split conformal prediction** (Vovk and co-authors). Keep a **calibration set** that the model has not seen, collect the absolute errors there, and take the

$$\lceil (n+1)\,c \rceil\text{-th smallest of the } n \text{ errors} \tag{1}$$

as the half width: $\hat y \pm q$. If the errors are **exchangeable** (their order does not matter), coverage is at least $c$, for any model and any distribution.

A time series is not exchangeable: its errors drift and cluster. The method is still useful, computed on a **sliding** window of recent errors, but the guarantee is gone and coverage must be checked (10.6).

## The picture

Seasonal naive, one day ahead: half width from the last 100 errors, recomputed every day.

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
double[] errors = Enumerable.Range(7, y.Length - 7).Select(t => y[t] - y[t - 7]).ToArray();
double[] width = Enumerable.Range(100, errors.Length - 100).Select(i => Intervals.ConformalHalfWidth<double>(errors.AsSpan(i - 100, 100), 0.9)).ToArray();
NewFigure(9, 4.2); Plot(Arange(width.Length), errors[100..].Map(e => Math.Abs(e)), Gray, 0.6, label: "|error|"); Plot(Arange(width.Length), width, Blue, 2, label: "90 % half width"); Legend("upper left"); XLabel("day"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (double level in new[] { 0.8, 0.9 })
{
    int inside = 0;
    for (int i = 100; i < errors.Length; i++)
        if (Math.Abs(errors[i]) <= Intervals.ConformalHalfWidth<double>(errors.AsSpan(i - 100, 100), level)) inside++;
    Console.WriteLine($"nominal {level:P0}: covered {inside / (double)(errors.Length - 100):P1}");
}
var few = Intervals.ConformalHalfWidth<Decimal64>(errors[..8].Select(e => Decimal64.CreateChecked(e)).ToArray(), Decimal64.Parse("0.9", CultureInfo.InvariantCulture));
Console.WriteLine($"with only 8 calibration errors, the 90 % half width is {few}");
```

```text
nominal 80 %: covered 78.7 %
nominal 90 %: covered 89.0 %
with only 8 calibration errors, the 90 % half width is Infinity
```

## Check

On exchangeable errors the guarantee holds: pure noise, many trials.

```ndsharp
var random = new Random(8);
int hits = 0;
for (int trial = 0; trial < 5000; trial++)
{
    var calibration = Enumerable.Range(0, 50).Select(_ => Simulation.StandardNormal(random)).ToArray();
    if (Math.Abs(Simulation.StandardNormal(random)) <= Intervals.ConformalHalfWidth<double>(calibration, 0.9)) hits++;
}
Console.WriteLine($"coverage on noise {hits / 5000.0:P1}");
Check(Abs(hits / 5000.0 - 0.9) < 0.02, "guarantee");
```

```text
coverage on noise 90.7 %
```

### Answer

Use its recent errors. The sliding conformal width covers 78.7 % for a nominal 80 % and 89.0 % for 90 %. On pure noise the guarantee shows (about 90 %). With 8 calibration errors a 90 % statement is impossible, and the function honestly returns infinity.

## Limits

The interval is symmetric and has the same width for easy and hard days, unless the errors are scaled by a model of the spread (8.3). The guarantee is on average, not for each particular day.

## Exercises

1. How many calibration errors are needed at least for 95 %?
2. Why must the calibration set not be used in fitting?

### Solutions

1. 19, since $\lceil 20\cdot0.95\rceil=19$.
2. Its errors there would be smaller than on new data.

## Summary

- Rank of past errors gives the width.
- Guaranteed for exchangeable errors, to be checked on series.
