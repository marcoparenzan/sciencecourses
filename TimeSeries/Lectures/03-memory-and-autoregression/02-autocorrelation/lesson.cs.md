# 3.2 Autocorrelation

**Question.** How much memory does a series have, and at which distances?

**You need:** 3.1. **You get:** the correlogram and its error bars.

## The idea

The **autocovariance** and **autocorrelation** at lag $k$ are estimated by

$$c_k = \frac1n\sum_{t=k+1}^{n}(y_t-\bar y)(y_{t-k}-\bar y), \qquad r_k = \frac{c_k}{c_0} \tag{1}$$

The plot of $r_k$ against $k$ is the **correlogram**. Note the divisor $n$ although there are only $n-k$ terms: it shrinks the far lags a little, and in return the resulting matrix of autocovariances is always a legitimate one (lesson 3.8 needs that).

What to read:

- a slow decay: a trend or a walk;
- peaks at $m, 2m, \dots$: a season of length $m$;
- one or two large values then nothing: short memory.

For white noise each $r_k$ is about normal with variance $1/n$: values inside $\pm 1.96/\sqrt n$ are compatible with no memory. Among 40 lags, about two fall outside by chance.

## The picture

Correlograms of a **simulated** AR series, of the **simulated** daily energy and of noise.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] ar = Column<double>("ar2.csv", 1), energy = Column<double>("energy.csv", 1), noise = Column<double>("noise.csv", 1);
double[] lags = Arange(30).Map(i => i + 1);
NewFigure(9, 8);
int panel = 1;
foreach (var (name, v) in new[] { ("AR", ar), ("energy", energy), ("noise", noise) })
{
    double limit = 1.96 / Math.Sqrt(v.Length);
    Subplot(3, 1, panel++); Bar(lags, SeriesStatistics.Acf<double>(v, 30)[1..], 0.4, Blue);
    Plot(lags, lags.Map(_ => limit), Gray, 1, "--"); Plot(lags, lags.Map(_ => -limit), Gray, 1, "--"); Title(name); XLabel("lag");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
static void Show<T>(string name, T[] v, params int[] at) where T : IFloatingPointIeee754<T>
{
    T[] r = SeriesStatistics.Acf<T>(v, at.Max());
    Console.WriteLine($"{name,-7} {typeof(T).Name,-9} " + string.Join("  ", at.Select(k => $"r{k} = {double.CreateChecked(r[k]):0.000}")));
}
Show("AR", ar, 1, 2, 5); Show("energy", energy, 1, 7, 14); Show("noise", noise, 1, 2, 5);
Show("AR", Column<float>("ar2.csv", 1), 1, 2, 5); Show("AR", Column<Decimal64>("ar2.csv", 1), 1, 2, 5);
```

```text
AR      Double    r1 = 0.787  r2 = 0.452  r5 = -0.088
energy  Double    r1 = 0.546  r7 = 0.946  r14 = 0.931
noise   Double    r1 = -0.019  r2 = -0.009  r5 = 0.045
AR      Single    r1 = 0.787  r2 = 0.452  r5 = -0.088
AR      Decimal64 r1 = 0.787  r2 = 0.452  r5 = -0.088
```

## Check

$r_0 = 1$, and every $r_k$ lies between $-1$ and $1$.

```ndsharp
double[] all = SeriesStatistics.Acf<double>(energy, 200);
Check(all[0] == 1 && all.All(v => Math.Abs(v) <= 1), "bounded");
Console.WriteLine($"largest of noise lags 1..30: {SeriesStatistics.Acf<double>(noise, 30)[1..].Max(Math.Abs):0.000}; band {1.96 / Math.Sqrt(noise.Length):0.000}");
```

```text
largest of noise lags 1..30: 0.079; band 0.088
```

### Answer

As much as the correlogram shows. The AR series remembers the last step ($r_1 = 0.787$, $r_2 = 0.452$) and then little. The energy series remembers the same weekday: $r_7 = 0.946$ against $r_1 = 0.546$. The noise stays inside the band, its largest value 0.079 against 0.088.

## Limits

With a trend or a season, the correlogram mostly shows the trend or the season. Remove them first to see the rest (3.5).

## Exercises

1. Why does the energy series have $r_7$ larger than $r_1$?
2. How does the band change with four times more data?

### Solutions

1. Seven days back is the same weekday; one day back can be a weekend against a weekday.
2. It halves.

## Summary

- $r_k$ measures straight-line memory at distance $k$.
- The shape of the correlogram suggests the model.
