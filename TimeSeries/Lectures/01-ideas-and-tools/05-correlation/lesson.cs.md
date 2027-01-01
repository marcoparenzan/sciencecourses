# 1.5 Correlation: together, late, or by accident

**Question.** Two series move alike. Does one say something about the other?

**You need:** 1.4. **You get:** correlation, cross-correlation by lag, and the spurious case.

## The idea

For pairs $(x_t, y_t)$ Pearson's correlation is

$$r = \frac{\sum (x_t-\bar x)(y_t-\bar y)}{\sqrt{\sum (x_t-\bar x)^2}\,\sqrt{\sum (y_t-\bar y)^2}} \in [-1, 1] \tag{1}$$

It is the cosine of the angle between the two centred series, seen as vectors. It measures **straight-line** association only.

In time there is one more question, **how late**. The cross-correlation at lag $k$ pairs $x_t$ with $y_{t+k}$:

$$r_{xy}(k) = \mathrm{corr}(x_t,\; y_{t+k}) \tag{2}$$

A peak at $k>0$ says that $x$ **leads** $y$ by $k$ steps: $x$ may help to forecast $y$.

Correlation is not cause: a third thing may drive both. In time series there is also a trap of its own. Two **independent** random walks often show a large $r$, because each wanders far from its mean and the two wanderings line up by chance. This is **spurious correlation**. The remedy is to correlate the **changes**.

## The picture

**Simulated** data: $y$ follows $x$ five steps later. Below it, 100 random walks built independently of one another, to be taken in 50 pairs.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();

// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] t = Column<double>("pairs.csv", 0), x = Column<double>("pairs.csv", 1), y = Column<double>("pairs.csv", 2);
double[][] walks = Enumerable.Range(0, 100).Select(i => Column<double>("walks.csv", i)).ToArray();
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(t[..60], x[..60], Blue, 1.5, label: "x"); Plot(t[..60], y[..60], Orange, 1.5, label: "y"); Legend("upper right");
Subplot(2, 1, 2); foreach (var walk in walks.Take(20)) Plot(t, walk, Gray, 0.6); Title("20 of the walks"); XLabel("t");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

First at lag 0 and at every lag from $-10$ to $10$.

```ndsharp
static T Pearson<T>(ReadOnlySpan<T> u, ReadOnlySpan<T> v) where T : IFloatingPointIeee754<T>
{
    T mu = SeriesStatistics.Mean<T>(u), mv = SeriesStatistics.Mean<T>(v), uv = T.Zero, uu = T.Zero, vv = T.Zero;
    for (int i = 0; i < u.Length; i++)
    {
        uv += (u[i] - mu) * (v[i] - mv);
        uu += (u[i] - mu) * (u[i] - mu);
        vv += (v[i] - mv) * (v[i] - mv);
    }
    return uv / (T.Sqrt(uu) * T.Sqrt(vv));
}
static T Lagged<T>(T[] u, T[] v, int k) where T : IFloatingPointIeee754<T>
{
    int n = u.Length - Math.Abs(k);
    return Pearson<T>(u.AsSpan(Math.Max(-k, 0), n), v.AsSpan(Math.Max(k, 0), n));
}
double[] lags = Arange(21).Map(i => i - 10);
double[] ccf = lags.Map(k => Lagged<double>(x, y, (int)k));
int best = (int)lags[Enumerable.Range(0, 21).MaxBy(i => ccf[i])];
Console.WriteLine($"x and y at lag 0: {Lagged<double>(x, y, 0):0.000}; largest at lag {best}: {Lagged<double>(x, y, best):0.000}");
NewFigure(9, 4.2); Bar(lags, ccf, 0.4, Blue); XLabel("lag k"); YLabel("corr(x_t, y_{t+k})"); ShowFigure();
```

```text
x and y at lag 0: 0.035; largest at lag 5: 0.893
```

![Figure 2](lesson.cs_images/cell-006-1.png)

Now 50 pairs of walks that have nothing to do with each other: the correlation of each pair, of the walks as they are and of their changes.

```ndsharp
static double[] Change(double[] v) => SeriesStatistics.Difference<double>(v, 1);
double[] levels = Enumerable.Range(0, 50).Select(i => Pearson<double>(walks[2 * i], walks[2 * i + 1])).ToArray();
double[] changes = Enumerable.Range(0, 50).Select(i => Pearson<double>(Change(walks[2 * i]), Change(walks[2 * i + 1]))).ToArray();
Console.WriteLine($"walks:   |r| > 0.5 in {levels.Count(r => Math.Abs(r) > 0.5)} of 50 pairs, largest {levels.Max(Math.Abs):0.000}");
Console.WriteLine($"changes: |r| > 0.5 in {changes.Count(r => Math.Abs(r) > 0.5)} of 50 pairs, largest {changes.Max(Math.Abs):0.000}");
NewFigure(9, 4.2);
Plot(Arange(50), levels, Orange, 1, "o", "walks", 5); Plot(Arange(50), changes, Blue, 1, "o", "changes", 5);
XLabel("pair"); YLabel("r"); YLim(-1, 1); Legend("lower right"); ShowFigure();
```

```text
walks:   |r| > 0.5 in 19 of 50 pairs, largest 0.906
changes: |r| > 0.5 in 0 of 50 pairs, largest 0.123
```

![Figure 3](lesson.cs_images/cell-008-1.png)

## Check

Equation (1) as a cosine, and the same generic method in decimal numbers.

```ndsharp
double[] cx = x.Map(v => v - SeriesStatistics.Mean<double>(x)), cy = y.Map(v => v - SeriesStatistics.Mean<double>(y));
double cosine = cx.Map(cy, (p, q) => p * q).Sum() / Math.Sqrt(cx.Sum(v => v * v) * cy.Sum(v => v * v));
Check(Abs(cosine - Pearson<double>(x, y)) < 1e-12, "cosine and r");
var r64 = Pearson<Decimal64>(Column<Decimal64>("walks.csv", 0), Column<Decimal64>("walks.csv", 1));
Console.WriteLine($"first pair of walks: double {levels[0]:0.000000}, Decimal64 {double.CreateChecked(r64):0.000000}");
```

```text
first pair of walks: double 0.359917, Decimal64 0.359917
```

### Answer

It depends on what was correlated. $x$ and $y$ look unrelated at lag 0 ($r=0.035$) and strongly related at lag 5 ($r=0.893$): $x$ leads. The walks have **no** relation at all, yet 19 pairs out of 50 show $|r|>0.5$, one of them 0.906. On their changes no pair goes beyond 0.123.

## Limits

Equation (1) misses curved relations: $y = x^2$ with $x$ symmetric around zero gives $r=0$. With many lags and many series, some large values appear by chance.

## Exercises

1. What happens to $r$ if $x$ is measured in other units, $x' = 3x + 10$?
2. Two series both rise steadily. What do you expect from their $r$, and what do you do?

### Solutions

1. Nothing: centring removes the 10, and the 3 cancels between top and bottom.
2. Close to 1, whatever their relation. Correlate the changes, or the remainders after removing the trend.

## Summary

- $r$ is a cosine: straight-line association, free of units.
- Cross-correlation by lag says who leads.
- Correlate changes, not wandering levels.
