# 8.5 Cross-correlation: who comes first

**Question.** Two series move together. Does one announce the other?

**You need:** 1.5, 3.5, 7.7. **You get:** finding a delay between two series.

## The idea

Correlate $x_t$ with $y_{t+k}$ for every shift $k$:

$$r_{xy}(k) = \mathrm{corr}(x_t,\, y_{t+k}) \tag{1}$$

A peak at $k>0$ says $x$ **leads** $y$ by $k$ steps: useful, since $x_t$ can then forecast $y_{t+k}$.

One trap. If both series have strong memory of their own, the peak is broad and neighbouring lags look significant too. **Prewhitening** removes this: fit an AR to $x$, apply the same filter to both, and correlate what is left. A true delay then stands out as a single spike.

## The picture

**Simulated**: $y$ follows $x$ four steps later.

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

double[] x = Column<double>("leadlag.csv", 1), y = Column<double>("leadlag.csv", 2);
double[] lags = Arange(25).Map(i => i - 12);
double[] raw = Correlation.Cross<double>(x, y, 12);
var ar = ArModel.FitYuleWalker<double>(x, 1);
double[] Filtered(double[] s) => Enumerable.Range(1, s.Length - 1).Select(t => s[t] - ar.Phi[0] * s[t - 1]).ToArray();
double[] white = Correlation.Cross<double>(Filtered(x), Filtered(y), 12);
NewFigure(9, 7);
Subplot(3, 1, 1); Plot(Arange(100), x[..100], Blue, 1.2, label: "x"); Plot(Arange(100), y[..100], Orange, 1.2, label: "y"); Legend("upper right");
Subplot(3, 1, 2); Bar(lags, raw, color: Blue, width: 0.6); Title("cross-correlation");
Subplot(3, 1, 3); Bar(lags, white, color: Orange, width: 0.6); Title("after prewhitening"); XLabel("k");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

```ndsharp
int Peak(double[] r) => Array.IndexOf(r, r.Max()) - 12;
Console.WriteLine($"peak at k = {Peak(raw)} ({raw.Max():0.000}); neighbours {raw[Peak(raw) + 11]:0.000} and {raw[Peak(raw) + 13]:0.000}");
Console.WriteLine($"prewhitened peak at k = {Peak(white)} ({white.Max():0.000}); neighbours {white[Peak(white) + 11]:0.000} and {white[Peak(white) + 13]:0.000}");
```

```text
peak at k = 4 (0.808); neighbours 0.648 and 0.679
prewhitened peak at k = 4 (0.537); neighbours -0.027 and 0.004
```

## Check

Use the delay to forecast: $y_{t} \approx b\,x_{t-4}$, against the last value of $y$.

```ndsharp
double b = Enumerable.Range(4, 296).Sum(t => x[t - 4] * y[t]) / Enumerable.Range(4, 296).Sum(t => x[t - 4] * x[t - 4]);
double lead = Math.Sqrt(Enumerable.Range(300, 100).Average(t => Math.Pow(y[t] - b * x[t - 4], 2)));
double naive = Math.Sqrt(Enumerable.Range(300, 100).Average(t => Math.Pow(y[t] - y[t - 4], 2)));
Console.WriteLine($"b = {b:0.00}; four steps ahead: RMSE with the leading series {lead:0.00}, last value of y {naive:0.00}");
Check(lead < naive, "the leading series helps");
```

```text
b = 0.80; four steps ahead: RMSE with the leading series 1.08, last value of y 2.01
```

### Answer

Yes, by four steps. The raw peak is 0.81 with high neighbours (0.65, 0.68); after prewhitening it is a single spike of 0.54 with nothing beside it. Using $x_{t-4}$ the four step error is 1.08, against 2.01 with the last value of $y$.

## Limits

Leading is not causing: a third variable can drive both with different delays. Trends must be removed first (8.6). With many lags tried, some peak appears by chance.

## Exercises

1. What does a peak at $k=-3$ mean?
2. Why does the autocorrelation of $x$ widen the peak?

### Solutions

1. $y$ leads $x$ by three steps.
2. Neighbouring values of $x$ are alike, so neighbouring shifts correlate almost as well.

## Summary

- The lag of the peak is the delay.
- Prewhiten before reading it.
