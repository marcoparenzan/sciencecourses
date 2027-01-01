# 8.6 Spurious regression

**Question.** The regression has a high $R^2$. Should we believe it?

**You need:** 8.5, 3.4, 2.4. **You get:** how to tell a real link from two wanderings.

## The idea

Granger and Newbold (1974): regress one random walk on another, **independent** one, and the usual output often shows a strong, "significant" link. Both wander, and wandering things agree by chance over long stretches.

The clue is in the **residuals**: they wander too. Ordinary regression theory assumes they do not, so its $R^2$ and tests mean nothing.

Two remedies. Regress the **differences**. Or check for **cointegration** (Engle and Granger, 1987): if some combination $y_t - a - b x_t$ is stationary, the two series really are tied, and their levels may be regressed.

## The picture

**Simulated**: $a$ and $b$ are independent; $c$ is built from $a$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Correlogram(int rows, int cols, int index, double[] values, int n, string title)
{
    var k = Arange(values.Length - 1).Map(i => i + 1);
    var band = 1.96 / Math.Sqrt(n);
    Subplot(rows, cols, index); Bar(k, values[1..], color: Blue, width: 0.5); Plot(k, k.Map(_ => band), Gray, 1, "--"); Plot(k, k.Map(_ => -band), Gray, 1, "--"); Title(title);
}

double[] a = Column<double>("walks.csv", 1), b = Column<double>("walks.csv", 2), c = Column<double>("walks.csv", 3);
static (double Intercept, double Slope, double[] Residuals, double R2) Line(double[] x, double[] y)
{
    double mx = x.Average(), my = y.Average();
    double slope = x.Zip(y, (u, v) => (u - mx) * (v - my)).Sum() / x.Sum(u => (u - mx) * (u - mx));
    double intercept = my - slope * mx;
    double[] e = y.Zip(x, (v, u) => v - intercept - slope * u).ToArray();
    return (intercept, slope, e, 1 - e.Sum(v => v * v) / y.Sum(v => (v - my) * (v - my)));
}
var false_ = Line(a, b); var true_ = Line(a, c);
double[] t = Arange(300);
NewFigure(9, 7);
Subplot(3, 1, 1); Plot(t, a, Blue, 1.2, label: "a"); Plot(t, b, Orange, 1.2, label: "b"); Plot(t, c, Green, 1.2, label: "c"); Legend("upper left");
Subplot(3, 1, 2); Plot(t, false_.Residuals, Orange, 1); Title("residuals of b on a");
Subplot(3, 1, 3); Plot(t, true_.Residuals, Green, 1); Title("residuals of c on a");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
foreach (var (name, fit, y) in new[] { ("b on a (unrelated)", false_, b), ("c on a (tied)", true_, c) })
{
    var differences = Line(SeriesStatistics.Difference<double>(a), SeriesStatistics.Difference<double>(y));
    Console.WriteLine($"{name,-20} levels: slope {fit.Slope,6:0.00}, R2 {fit.R2:0.00}, r1 of residuals {SeriesStatistics.Acf<double>(fit.Residuals, 1)[1]:0.00}, ADF {Stationarity.Adf<double>(fit.Residuals).Statistic:0.00}; differences: R2 {differences.R2:0.000}");
}
```

```text
b on a (unrelated)   levels: slope   1.26, R2 0.36, r1 of residuals 0.97, ADF -2.34; differences: R2 0.000
c on a (tied)        levels: slope   0.53, R2 0.89, r1 of residuals 0.01, ADF -5.83; differences: R2 0.181
```

## Check

How often do unrelated walks reach an $R^2$ above 0.3? And unrelated white noises?

```ndsharp
var random = new Random(4);
int walks = 0, noises = 0;
for (int run = 0; run < 500; run++)
{
    if (Line(Simulation.RandomWalk<double>(random, 300), Simulation.RandomWalk<double>(random, 300)).R2 > 0.3) walks++;
    if (Line(Enumerable.Range(0, 300).Select(_ => Simulation.StandardNormal(random)).ToArray(), Enumerable.Range(0, 300).Select(_ => Simulation.StandardNormal(random)).ToArray()).R2 > 0.3) noises++;
}
Console.WriteLine($"R2 above 0.3 in 500 pairs: random walks {walks / 500.0:P0}, white noises {noises / 500.0:P0}");
Check(walks > 50 && noises == 0, "spurious regression is common");
```

```text
R2 above 0.3 in 500 pairs: random walks 33 %, white noises 0 %
```

### Answer

Not by itself. The unrelated walks reach $R^2=0.36$, with residuals correlated 0.97 and an ADF statistic of only −2.34; in differences the link vanishes. The tied pair has white residuals (ADF −5.83) and keeps a link in differences. About a third of unrelated pairs of walks exceed $R^2=0.3$; white noises never do.

## Limits

The ADF limits printed in 3.4 are not the right ones for residuals of a fitted regression: Engle and Granger give stricter ones (about −3.34 at 5 % for two series). Differencing throws away the long run link when there is one.

## Exercises

1. Why are two series with a trend always correlated?
2. Give an example of a cointegrated pair.

### Solutions

1. Both are correlated with time.
2. Prices of the same good in two nearby markets, or the level of a tank measured by two drifting-free sensors.

## Summary

- Wandering series correlate by chance.
- Look at the residuals; difference or test cointegration.
