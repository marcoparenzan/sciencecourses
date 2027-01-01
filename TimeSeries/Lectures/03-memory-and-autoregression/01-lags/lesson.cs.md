# 3.1 Lags

**Question.** How do we look at the link between a value and the ones before it?

**You need:** 1.5. **You get:** the lag operator and the lag plot.

## The idea

The series **lagged** by $k$ is $y_{t-k}$: the same values, moved $k$ steps later. The **lag operator** $B$ writes it compactly:

$$B y_t = y_{t-1}, \qquad B^k y_t = y_{t-k} \tag{1}$$

Differences become polynomials in $B$: $\nabla y_t = (1-B)\,y_t$ and the seasonal difference is $(1-B^m)\,y_t$. Parts 3 and 7 write whole models this way.

The **lag plot** draws the points $(y_{t-k}, y_t)$. A cloud with a direction says that the value $k$ steps ago carries information about today; a round cloud says it does not, at least not along a straight line.

A practical warning: lagging shortens the data. With lag $k$ only $n-k$ pairs exist, and the first $k$ values have no partner.

## The picture

Lag 1 and lag 5 of a **simulated** AR series, and lag 1 of noise.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("ar2.csv", 1), e = Column<double>("noise.csv", 1);
NewFigure(10, 4.2);
Subplot(1, 3, 1); Plot(y[..^1], y[1..], Blue, 1, "o", markerSize: 3); Title("AR, lag 1");
Subplot(1, 3, 2); Plot(y[..^5], y[5..], Blue, 1, "o", markerSize: 3); Title("AR, lag 5");
Subplot(1, 3, 3); Plot(e[..^1], e[1..], Gray, 1, "o", markerSize: 3); Title("noise, lag 1");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

A number for each cloud: the correlation of the pairs.

```ndsharp
static void Lag<T>(string name, T[] v, int k) where T : IFloatingPointIeee754<T> =>
    Console.WriteLine($"{name,-6} lag {k}: {v.Length - k} pairs, r = {double.CreateChecked(Correlation.Pearson<T>(v.AsSpan(k), v.AsSpan(0, v.Length - k))):0.000}");
Lag("AR", y, 1); Lag("AR", y, 5); Lag("AR", y, 20); Lag("noise", e, 1);
Lag("AR", Column<Decimal64>("ar2.csv", 1), 1);
```

```text
AR     lag 1: 599 pairs, r = 0.787
AR     lag 5: 595 pairs, r = -0.088
AR     lag 20: 580 pairs, r = -0.073
noise  lag 1: 499 pairs, r = -0.019
AR     lag 1: 599 pairs, r = 0.787
```

## Check

The seasonal difference $(1-B^7)$ written out, against the library.

```ndsharp
double[] diff = SeriesStatistics.Difference<double>(y, 7);
Check(diff.Length == y.Length - 7 && Enumerable.Range(0, diff.Length).All(t => diff[t] == y[t + 7] - y[t]), "(1 - B^7) y");
Console.WriteLine($"{diff.Length} differences from {y.Length} values");
```

```text
593 differences from 600 values
```

### Answer

With the lag plot and the correlation of its pairs. For the AR series the cloud at lag 1 has a clear direction ($r = 0.787$); at lag 5 almost none ($-0.088$). Noise gives a round cloud at lag 1 ($-0.019$).

## Limits

A lag plot shows two instants at a time. A link through three values, or one that changes with the season, stays hidden.

## Exercises

1. Expand $(1-B)^2 y_t$.
2. Is $(1-B)(1-B^7)$ the same as $(1-B^7)(1-B)$?

### Solutions

1. $y_t - 2y_{t-1} + y_{t-2}$.
2. Yes: polynomials in $B$ commute.

## Summary

- $B$ moves a series one step back.
- The lag plot shows what a value says about a later one.
