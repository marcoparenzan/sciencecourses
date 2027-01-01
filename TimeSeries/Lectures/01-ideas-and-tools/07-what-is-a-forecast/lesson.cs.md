# 1.7 What a forecast is

**Question.** If one number must stand for an uncertain future, which number?

**You need:** mean, median, quantile. **You get:** loss functions and the forecast each one asks for.

## The idea

The future value $Y$ is a random variable. The complete forecast is its **distribution**, given what is known. A single number $f$, a **point forecast**, summarises it, and the right summary depends on what an error costs: the **loss** $L(Y - f)$. The best forecast minimises the expected loss.

- Squared error, $L(e)=e^2$. Differentiating, $\frac{d}{df}\mathrm E[(Y-f)^2] = -2(\mathrm E[Y]-f) = 0$: the best $f$ is the **mean**.
- Absolute error, $L(e)=|e|$. The derivative is $P(Y<f) - P(Y>f) = 0$: the best $f$ is the **median**.
- Pinball loss, where being short costs $p$ and being over costs $1-p$:

$$L_p(e) = \max(p\,e,\;(p-1)\,e) \tag{1}$$

The derivative is $P(Y<f) - p = 0$: the best $f$ is the **quantile** of level $p$.

So "the forecast is 10" is not a complete sentence until we know which of these 10 is.

## The picture

1000 **simulated** waiting times, with a long tail.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("waits.csv", 1);
double[] edges = Arange(31).Map(i => i);
double[] counts = edges.Map(e => (double)y.Count(v => v >= e && v < e + 1));
NewFigure(9, 4.2); Bar(edges.Map(e => e + 0.5), counts, 0.9, Gray); XLabel("minutes"); YLabel("cases"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Do not trust the derivations: search for the best $f$ numerically, with a golden-section search, one loss at a time.

```ndsharp
static T Best<T>(T[] v, Func<T, T> loss) where T : IFloatingPointIeee754<T> =>
    ExponentialSmoothing.GoldenSection<T>(f => v.Aggregate(T.Zero, (sum, x) => sum + loss(x - f)), v.Aggregate(T.Min), v.Aggregate(T.Max));

static void Search<T>() where T : IFloatingPointIeee754<T>
{
    T[] v = Column<T>("waits.csv", 1);
    T p = T.CreateChecked(0.9);
    T squared = Best(v, e => e * e), absolute = Best(v, T.Abs), pinball = Best(v, e => T.Max(p * e, (p - T.One) * e));
    Console.WriteLine(string.Create(CultureInfo.InvariantCulture,
        $"{typeof(T).Name,-9} squared {double.CreateChecked(squared):0.00}   absolute {double.CreateChecked(absolute):0.00}   pinball 0.9 {double.CreateChecked(pinball):0.00}"));
}
Search<float>(); Search<double>(); Search<Decimal64>();
```

```text
Single    squared 6.22   absolute 4.52   pinball 0.9 12.87
Double    squared 6.22   absolute 4.52   pinball 0.9 12.87
Decimal64 squared 6.22   absolute 4.52   pinball 0.9 12.81
```

## Check

The first two minima must be the mean and the median. The third has a catch: with 1000 values and $p=0.9$, $np=900$ is a whole number, and the pinball loss is **flat** between the 900th and the 901st value. Every number in that stretch is a 0.9 quantile, so the check compares the losses, not the positions.

```ndsharp
double mean = SeriesStatistics.Mean<double>(y), med = SeriesStatistics.Quantile<double>(y, 0.5), q90 = SeriesStatistics.Quantile<double>(y, 0.9);
Console.WriteLine($"mean {mean:0.00}, median {med:0.00}, quantile 0.9 {q90:0.00}");
Check(Abs(Best<double>(y, e => e * e) - mean) < 0.01, "squared error gives the mean");
Check(Abs(Best<double>(y, Math.Abs) - med) < 0.01, "absolute error gives the median");
Func<double, double> pinballLoss = e => Math.Max(0.9 * e, -0.1 * e);
double[] sorted = y.Order().ToArray();
double found = Best<double>(y, pinballLoss);
Console.WriteLine($"flat from {sorted[899]:0.00} to {sorted[900]:0.00}; the search stopped at {found:0.00}");
Check(Abs(y.Average(v => pinballLoss(v - found)) - y.Average(v => pinballLoss(v - q90))) < 1e-6, "same loss as the quantile");
```

```text
mean 6.22, median 4.52, quantile 0.9 12.72
flat from 12.71 to 12.87; the search stopped at 12.87
```

### Answer

The one that the cost of errors asks for: here the mean is 6.22 minutes, the median 4.52 and the 0.9 quantile about 12.8. Same data, three correct forecasts.

## Limits

These are forecasts from a fixed distribution. In a series the distribution changes with what is known at time $T$: finding that conditional distribution is the work of the models that follow.

## Exercises

1. A shop loses 4 for each unit missing and 1 for each unit left over. Which quantile of the demand should it stock?
2. Why can MAE and RMSE rank two methods differently?

### Solutions

1. Missing costs $p=4/5$ of the total: the 0.8 quantile.
2. They reward different targets, median and mean, and RMSE weighs large errors more.

## Summary

- The full forecast is a distribution.
- Squared loss: mean. Absolute loss: median. Pinball loss: quantile.
