# 12.3 Four kinds of outliers

**Question.** A value is strange. Was the sensor wrong, or did the process really receive a blow?

**You need:** 12.1, 3.7. **You get:** what each kind of disturbance does to an autoregression.

## The idea

For a series that follows $y_t = \phi y_{t-1} + e_t$, four disturbances of size $\omega$ at time $T$ (Fox, 1972; Tsay, 1988):

| Kind | Added to $y_{T+k}$ | Added to the residual $e_{T+k}$ |
|---|---|---|
| **Additive** | $\omega$ at $k=0$ | $\omega$, then $-\phi\omega$ |
| **Innovational** | $\omega\phi^k$ | $\omega$ only |
| **Level shift** | $\omega$ | $\omega$, then $(1-\phi)\omega$ |
| **Temporary change** | $\omega\delta^k$ | $\omega$, then $(\delta-\phi)\delta^{k-1}\omega$ |

An **additive** outlier is a wrong reading: correct it. An **innovational** one is a real blow that the process remembers: it is part of the history. The residuals carry the **signature** that tells them apart. When $\delta = \phi$ the last and the second are the **same shape**, and no method can separate them.

## The picture

The four shapes in the series and in the residuals, $\phi = 0.7$, $\delta = 0.9$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

int n = 30, at = 5;
NewFigure(9, 8);
var kinds = Enum.GetValues<OutlierKind>();
for (int i = 0; i < 4; i++)
{
    double[] shape = OutlierSearch.Shape<double>(kinds[i], n, at, 0.9, [0.7], []);
    double[] residual = Arange(n).Map(t => shape[(int)t] - (t > 0 ? 0.7 * shape[(int)t - 1] : 0));
    Subplot(4, 2, 2 * i + 1); Bar(Arange(n), shape, color: Blue, width: 0.6); Title($"{kinds[i]}: series");
    Subplot(4, 2, 2 * i + 2); Bar(Arange(n), residual, color: Orange, width: 0.6); Title("residuals");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

For a disturbance at a known time, its size is a least squares fit of the signature to the residuals:

$$\hat\omega = \frac{\sum_k s_k\, e_{T+k}}{\sum_k s_k^2}, \qquad \tau = \frac{\hat\omega}{\sigma}\sqrt{\textstyle\sum_k s_k^2} \tag{1}$$

The **simulated** series has a disturbance at 220: which shape fits best?

```ndsharp
static void Fit<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("disturbed.csv", 1);
    T phi = T.CreateChecked(0.7), mean = T.CreateChecked(50);
    var e = Enumerable.Range(0, y.Length).Select(t => y[t] - mean - (t > 0 ? phi * (y[t - 1] - mean) : T.Zero)).ToArray();
    Console.Write($"{typeof(T).Name,-9}");
    foreach (var kind in Enum.GetValues<OutlierKind>())
    {
        T[] shape = OutlierSearch.Shape<T>(kind, y.Length, 220, 0.9, [phi], []);
        T cross = T.Zero, square = T.Zero;
        // Only 30 samples after the event: the later disturbance at 310 is left out.
        for (int t = 220; t < 250; t++)
        {
            T s = shape[t] - (t > 220 ? phi * shape[t - 1] : T.Zero);
            cross += s * e[t]; square += s * s;
        }
        Console.Write($" {kind} {double.CreateChecked(cross / square):0.0} (t {double.CreateChecked(cross / T.Sqrt(square)):0.0})");
    }
    Console.WriteLine();
}
Fit<double>(); Fit<Decimal64>();
```

```text
Double    Additive 2.7 (t 3.3) Innovational 5.7 (t 5.7) LevelShift 6.6 (t 12.6) Temporary 8.1 (t 8.9)
Decimal64 Additive 2.7 (t 3.3) Innovational 5.7 (t 5.7) LevelShift 6.6 (t 12.6) Temporary 8.1 (t 8.9)
```

## Check

The residual signatures of the table, from the shapes.

```ndsharp
double[] level = OutlierSearch.Shape<double>(OutlierKind.LevelShift, 10, 3, 0.9, [0.7], []);
double[] signature = Arange(10).Map(t => level[(int)t] - (t > 0 ? 0.7 * level[(int)t - 1] : 0));
Console.WriteLine("level shift in the residuals: " + string.Join(" ", signature.Select(v => v.ToString("0.0"))));
Check(Math.Abs(signature[3] - 1) < 1e-12 && Math.Abs(signature[9] - 0.3) < 1e-12, "1, then 1 - phi");
```

```text
level shift in the residuals: 0.0 0.0 0.0 1.0 0.3 0.3 0.3 0.3 0.3 0.3
```

### Answer

The shapes tell. At sample 220 the level shift fits best, with a size of 6.6 and a t value of 12.6, far above the temporary change (8.9), the innovational (5.7) and the additive (3.3). The recipe did change the level there, by 7. A wrong reading would have left the signature $\omega, -\phi\omega$ and nothing else.

## Limits

The table needs the right $\phi$, and here it was given, as were the time and the mean. The next lesson drops the time; estimating the model on a disturbed series is the hard part.

## Exercises

1. A counter is reset and restarts from a new base. Which kind?
2. With $\phi = 0$, which two kinds coincide?

### Solutions

1. A level shift.
2. Additive and innovational: with no memory a blow and a wrong reading look the same.

## Summary

- Additive, innovational, level shift, temporary.
- Each leaves its own signature in the residuals.
