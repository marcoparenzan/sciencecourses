# 10.6 Coverage: are the intervals honest?

**Question.** The model says 95 %. Is it 95 %?

**You need:** 10.3, 2.7. **You get:** how to test intervals.

## The idea

**Coverage** is the share of outcomes that fell inside the interval:

$$\hat c = \frac1n\sum_{t} \mathbf 1\{L_t \le y_t \le U_t\} \tag{1}$$

Compare it with the **nominal** level, on forecasts made in advance, horizon by horizon. With $n$ independent cases, $\hat c$ itself varies by about $\pm 2\sqrt{c(1-c)/n}$.

Coverage alone is not enough: an enormous interval covers everything. Between intervals of honest coverage, prefer the **narrower** (sharpness). And look at whether misses cluster in time.

## The picture

Seasonal naive forecasts 14 days ahead with intervals $\hat y\pm1.96\,s\sqrt{k}$, where $s$ comes from the first year and $k$ is the number of weeks ahead.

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
double s = Math.Sqrt(Enumerable.Range(7, 358).Average(t => Math.Pow(y[t] - y[t - 7], 2)));
var folds = RollingOrigin.Evaluate<double>(y, 365, 14, (train, h) => ReferenceForecasts.SeasonalNaive<double>(train, 7, h), 7, 0);
double[] horizon = Arange(14).Map(i => i + 1);
double[] Cover(double z, bool grow) => Arange(14).Map(i => folds.Average(f =>
{
    int h = (int)i;
    double half = z * s * (grow ? Math.Sqrt(h / 7 + 1) : 1);
    return Math.Abs(f.Actual[h] - f.Forecast[h]) <= half ? 1.0 : 0.0;
}));
NewFigure(9, 4.2); Plot(horizon, Cover(1.96, false), Orange, 2, "o-", "same width"); Plot(horizon, Cover(1.96, true), Blue, 2, "o-", "growing width");
Plot(horizon, horizon.Map(_ => 0.95), Gray, 1, "--", "nominal"); Legend("lower left"); XLabel("days ahead"); YLim(0.5, 1.02); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (var (level, z) in new[] { (0.8, 1.2816), (0.95, 1.96) })
{
    double[] fixedWidth = Cover(z, false), growing = Cover(z, true);
    Console.WriteLine($"nominal {level:P0}: week 1 {fixedWidth[..7].Average():P0}; week 2 same width {fixedWidth[7..].Average():P0}, growing {growing[7..].Average():P0}");
}
Console.WriteLine($"{folds.Length} origins; uncertainty of one coverage near 95 %: ±{2 * Math.Sqrt(0.95 * 0.05 / folds.Length):P0}");
```

```text
nominal 80 %: week 1 73 %; week 2 same width 71 %, growing 85 %
nominal 95 %: week 1 92 %; week 2 same width 89 %, growing 97 %
50 origins; uncertainty of one coverage near 95 %: ±6 %
```

## Check

The library function, on the first day ahead.

```ndsharp
double[] actual = folds.Select(f => f.Actual[0]).ToArray();
double[] lower = folds.Select(f => f.Forecast[0] - 1.96 * s).ToArray(), upper = folds.Select(f => f.Forecast[0] + 1.96 * s).ToArray();
double c = Accuracy.IntervalCoverage<double>(actual, lower, upper);
Check(Abs(c - Cover(1.96, false)[0]) < 1e-12, "same count");
Console.WriteLine($"{c:P1}");
```

```text
90.0 %
```

### Answer

Not quite. In the first week the 95 % intervals cover 92 % and the 80 % ones 73 %. In the second week a constant width covers 89 % while the growing one covers 97 %: too cautious instead of too bold. With 50 origins, each figure near 95 % is uncertain by about 6 points.

## Limits

Forecasts from overlapping origins are not independent, so the real uncertainty of the coverage is larger than the formula says.

## Exercises

1. Coverage 99 % for a nominal 80 %: is it good?
2. What does a run of consecutive misses suggest?

### Solutions

1. No: the intervals are far wider than needed.
2. The spread changes in time, or the forecast has drifted.

## Summary

- Count the outcomes inside, out of sample.
- Honest first, then narrow.
