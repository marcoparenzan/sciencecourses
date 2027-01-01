# 12.4 Finding them all

**Question.** Nobody says when. Can a program find the four disturbances and name them?

**You need:** 12.3, 9.1. **You get:** an iterative search that names what it finds.

## The idea

The iterative procedure (Chang, Tiao and Chen, 1988):

1. fit an ARMA to the series and take the residuals;
2. at **every** time and for **every** kind, estimate $\omega$ and its $\tau$;
3. if the largest $|\tau|$ passes a critical value, record it and **remove** its effect from the series;
4. repeat from 2 until nothing passes.

$\sigma$ is estimated from the **median** absolute residual, which outliers do not inflate. With $n=400$ and four kinds there are 1600 tries at every round: the critical value must be high, 3.5 to 4.5, not 2.

The weak point is step 1. A level shift makes the series look far more persistent than it is.

## The picture

The **simulated** series: four disturbances at samples 60, 140, 220 and 310.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("disturbed.csv", 1);
NewFigure(9, 3.8); Plot(Arange(y.Length), y, Gray, 1); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The search twice: with $\phi$ estimated on the whole series, and with $\phi$ estimated on the first 140 samples, before the level changes.

```ndsharp
static void Search<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("disturbed.csv", 1);
    T mean = SeriesStatistics.Quantile<T>(y.AsSpan(0, 100), T.CreateChecked(0.5));
    foreach (var (name, upTo) in new[] { ("whole series", y.Length), ("first 140", 140) })
    {
        T phi = ArModel.FitYuleWalker<T>(y.AsSpan(0, upTo), 1).Phi[0];
        var result = OutlierSearch.Find<T>(y, mean, [phi], [], critical: 4.5, delta: 0.9);
        Console.WriteLine($"{typeof(T).Name,-9} phi from {name}: {double.CreateChecked(phi):0.00}");
        foreach (var o in result.Outliers.OrderBy(o => o.Index))
            Console.WriteLine($"   {o.Index,4} {o.Kind,-12} size {double.CreateChecked(o.Size),5:0.0}  t {double.CreateChecked(o.Statistic),5:0.0}");
    }
}
Search<double>(); Search<Decimal64>();
```

```text
Double    phi from whole series: 0.94
     60 Additive     size   8.3  t   9.1
    140 Temporary    size   6.8  t   5.9
    220 Innovational size   5.5  t   4.8
    310 LevelShift   size   9.6  t   8.9
Double    phi from first 140: 0.64
     60 Additive     size   8.1  t   8.9
    140 Innovational size   6.0  t   5.6
    220 LevelShift   size   7.2  t  17.5
    310 Temporary    size   9.2  t   9.9
Decimal64 phi from whole series: 0.94
     60 Additive     size   8.3  t   9.1
    140 Temporary    size   6.8  t   5.9
    220 Innovational size   5.5  t   4.8
    310 LevelShift   size   9.6  t   8.9
Decimal64 phi from first 140: 0.64
     60 Additive     size   8.1  t   8.9
    140 Innovational size   6.0  t   5.6
    220 LevelShift   size   7.2  t  17.5
    310 Temporary    size   9.2  t   9.9
```

## Check

The series with the effects removed: its autocorrelation at lag 1 must come back to the recipe (0.7).

```ndsharp
double phi140 = ArModel.FitYuleWalker<double>(y.AsSpan(0, 140), 1).Phi[0];
var cleaned = OutlierSearch.Find<double>(y, SeriesStatistics.Quantile<double>(y.AsSpan(0, 100), 0.5), [phi140], [], critical: 4.5, delta: 0.9).Adjusted;
double before = SeriesStatistics.Acf<double>(y, 1)[1], after = SeriesStatistics.Acf<double>(cleaned, 1)[1];
NewFigure(9, 3.8); Plot(Arange(y.Length), y, Gray, 1); Plot(Arange(y.Length), cleaned, Blue, 1); XLabel("t"); ShowFigure();
Console.WriteLine($"lag 1 autocorrelation: {before:0.00} as recorded, {after:0.00} after removing the effects");
Check(Math.Abs(after - 0.7) < 0.1, "close to the recipe");
```

![Figure 2](lesson.cs_images/cell-008-1.png)

```text
lag 1 autocorrelation: 0.94 as recorded, 0.69 after removing the effects
```

### Answer

It finds all four, at 60, 140, 220 and 310, but the names depend on the model. With $\phi$ estimated on the whole series (0.94) only the additive one at 60 is named correctly: the others are confused, because the disturbances themselves inflated $\phi$. With $\phi = 0.64$ from the first 140 samples all four are right, and removing their effects brings the lag-1 autocorrelation from 0.94 back to 0.69.

## Limits

The search is greedy: one disturbance at a time, each judged with the others still in place, and two close ones can hide each other. It uses the whole series, so it is for **studying the past**, not for an alarm (9). Knowing a quiet stretch was a help that real data may not give.

## Exercises

1. Why is the standard deviation of the residuals a bad scale here?
2. What does a critical value of 2 produce on 400 clean samples?

### Solutions

1. The disturbances are inside it: they raise the scale and hide themselves.
2. Dozens of false outliers: with 1600 tries, 5 % of them pass 2.

## Summary

- Search every time and kind, remove, repeat.
- The model used to search decides the names.
