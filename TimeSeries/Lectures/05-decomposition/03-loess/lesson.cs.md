# 5.3 Local regression: LOESS

**Question.** Can a trend be estimated at the last point too, and bend freely?

**You need:** 5.1. **You get:** a smoother that reaches the ends.

## The idea

**LOESS** fits, around each target time $x$, a straight line to the nearest $q$ points, with weights that fall to zero at the edge of the neighbourhood:

$$w_i = \left(1 - \left|\frac{x_i - x}{h}\right|^3\right)^3 \tag{1}$$

$h$ being the distance to the farthest of the $q$ points. The value of that line at $x$ is the estimate.

Compared with a moving average: it reproduces straight lines exactly, also at the ends, where the neighbourhood is one-sided; and it can be evaluated between or beyond the observations.

The span $q$ is the only knob: small follows the noise, large irons out real bends.

## The picture

Three spans on the **simulated** bending series.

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

double[] y = Column<double>("curve.csv", 1), t = Arange(60);
static T[] Smooth<T>(T[] v, int span) where T : IFloatingPointIeee754<T> =>
    v.Select((_, i) => Stl.Loess<T>(v, ReadOnlySpan<T>.Empty, span, T.CreateChecked(i))).ToArray();
NewFigure(9, 4.5); Plot(t, y, Gray, 1, "o", "data", 4);
foreach (var (q, color) in new[] { (7, Orange), (21, Blue), (59, Green) }) Plot(t, Smooth(y, q), color, 2, label: $"span {q}");
Legend("upper left"); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Distance from the curve used to build the data, $20+0.9t-0.006t^2$.

```ndsharp
static void Distance<T>(int q) where T : IFloatingPointIeee754<T>
{
    T[] s = Smooth(Column<T>("curve.csv", 1), q);
    double rms = Math.Sqrt(s.Select((v, i) => Math.Pow(double.CreateChecked(v) - 20 - 0.9 * i + 0.006 * i * i, 2)).Average());
    Console.WriteLine($"{typeof(T).Name,-9} span {q,2}: RMS error {rms:0.00}, value at the last point {double.CreateChecked(s[^1]):0.00}");
}
foreach (int q in new[] { 5, 7, 13, 21, 35, 59 }) Distance<double>(q);
Distance<float>(21); Distance<Decimal64>(21);
```

```text
Double    span  5: RMS error 1.89, value at the last point 47.41
Double    span  7: RMS error 1.50, value at the last point 48.38
Double    span 13: RMS error 0.99, value at the last point 49.72
Double    span 21: RMS error 0.70, value at the last point 51.08
Double    span 35: RMS error 0.40, value at the last point 51.95
Double    span 59: RMS error 0.72, value at the last point 53.09
Single    span 21: RMS error 0.70, value at the last point 51.08
Decimal64 span 21: RMS error 0.70, value at the last point 51.08
```

## Check

A straight line must be reproduced everywhere, ends included.

```ndsharp
double[] line = Arange(40).Map(i => 5 - 0.5 * i);
double gap = Smooth(line, 11).Zip(line).Max(p => Math.Abs(p.First - p.Second));
Console.WriteLine($"largest gap {gap:0.0e0}");
Check(gap < 1e-9, "lines are exact");
```

```text
largest gap 7.1e-15
```

### Answer

Yes. LOESS reaches the last point and follows the bend. The RMS error from the true curve is smallest at span 35 (0.40): 5 follows noise (1.89), 59 is too stiff (0.72).

## Limits

At the ends the estimate leans on one side and is more uncertain. Extrapolating the local line far beyond the data is not a forecast method.

## Exercises

1. What does a span larger than the series do?
2. Why weights that fall smoothly to zero?

### Solutions

1. $h$ keeps growing, the weights become equal, and the result tends to one straight line.
2. So that a point entering or leaving the neighbourhood does not make the curve jump.

## Summary

- A weighted line around each point.
- The span trades noise against bias.
