# 5.1 Moving averages

**Question.** How long should the window be to see the trend and nothing else?

**You need:** 1.3. **You get:** the simplest trend estimate and what it does to a season.

## The idea

A **centred** moving average replaces each value with the mean of its neighbours:

$$\hat T_t = \frac1m\sum_{j=-k}^{k} y_{t+j}, \qquad m = 2k+1 \tag{1}$$

If the season has period $m$ and sums to zero over a cycle, a window of exactly $m$ values **cancels** it completely, whatever its shape. That is why the window length should equal the period.

When $m$ is even there is no central point: average two adjacent windows, which gives weight $1/(2m)$ to the two ends and $1/m$ to the rest (a **$2\times m$** average).

The price: no value for the first and last $k$ instants, and because it reads the future it describes the past only (1.2: not causal).

## The picture

The **simulated** monthly series with an additive season, smoothed with three windows.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

static void Panels(double[] x, params (string Name, double[] Values, string Color)[] parts)
{
    NewFigure(9, 2.2 * parts.Length);
    for (int i = 0; i < parts.Length; i++) { Subplot(parts.Length, 1, i + 1); Plot(x, parts[i].Values, parts[i].Color, 1); Title(parts[i].Name); }
    ShowFigure();
}
// Centred moving average of period m (a 2×m average when m is even). NaN where the window does not fit.
static T[] Centred<T>(T[] v, int m) where T : IFloatingPointIeee754<T>
{
    int half = m / 2;
    var result = Enumerable.Repeat(T.NaN, v.Length).ToArray();
    for (int t = half; t < v.Length - half; t++)
    {
        T sum = T.Zero;
        for (int i = -half; i <= half; i++) sum += m % 2 == 0 && Math.Abs(i) == half ? v[t + i] / T.CreateChecked(2) : v[t + i];
        result[t] = sum / T.CreateChecked(m);
    }
    return result;
}

double[] y = Column<double>("season.csv", 1), t = Arange(144);
NewFigure(9, 4.5); Plot(t, y, Gray, 0.8, label: "data");
foreach (var (m, color) in new[] { (5, Green), (12, Blue), (25, Orange) })
{
    double[] a = Centred(y, m);
    int k = m / 2;
    Plot(t[k..^k], a[k..^k], color, 2, label: $"window {m}");
}
Legend("upper left"); XLabel("month"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

How rough is each estimate? The trend was built as $200 + 0.6t$.

```ndsharp
static void Rough<T>(int m) where T : IFloatingPointIeee754<T>
{
    T[] a = Centred(Column<T>("season.csv", 1), m);
    var errors = a.Select((v, t) => (v, t)).Where(p => !T.IsNaN(p.v)).Select(p => Math.Pow(double.CreateChecked(p.v) - 200 - 0.6 * p.t, 2)).ToArray();
    Console.WriteLine($"{typeof(T).Name,-9} window {m,2}: RMS distance from the true trend {Math.Sqrt(errors.Average()):0.00}, defined at {errors.Length} months");
}
foreach (int m in new[] { 5, 11, 12, 13, 25 }) Rough<double>(m);
Rough<Decimal64>(12);
```

```text
Double    window  5: RMS distance from the true trend 11.37, defined at 140 months
Double    window 11: RMS distance from the true trend 1.66, defined at 134 months
Double    window 12: RMS distance from the true trend 0.80, defined at 132 months
Double    window 13: RMS distance from the true trend 1.43, defined at 132 months
Double    window 25: RMS distance from the true trend 0.85, defined at 120 months
Decimal64 window 12: RMS distance from the true trend 0.80, defined at 132 months
```

## Check

A pure season of period 12 must average to zero.

```ndsharp
double[] pure = Arange(60).Map(i => Math.Sin(2 * Math.PI * i / 12) + 0.5 * Math.Cos(4 * Math.PI * i / 12));
double[] flat = Centred(pure, 12)[6..^6];
Console.WriteLine($"largest value left: {flat.Max(Math.Abs):0.0e0}");
Check(flat.Max(Math.Abs) < 1e-12, "the season cancels");
```

```text
largest value left: 6.3e-16
```

### Answer

One period, 12 here. The distance from the true trend is 11.37 with a window of 5, 0.80 with 12, and about twice that with 11 or 13: only a whole cycle cancels the season.

## Limits

No values at the ends, exactly where a forecast needs them; one outlier moves $m$ neighbouring points.

## Exercises

1. Why is window 25 not much worse than 12 here?
2. What does a window of 12 do to a season of period 6?

### Solutions

1. 25 is close to two cycles plus one point: the season nearly cancels, and more points average out more noise, at the price of 24 missing months.
2. It cancels it too: 12 holds two whole cycles of 6.

## Summary

- A window of one period removes the season.
- Centred averages describe, they do not forecast.
