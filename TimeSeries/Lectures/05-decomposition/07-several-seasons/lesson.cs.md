# 5.7 Several seasons and Fourier terms

**Question.** Hourly data have a day and a week. How are both modelled?

**You need:** 5.4, 2.3. **You get:** two periods at once, and seasons as sines.

## The idea

Two ways.

**Peel them off.** STL with period 24, then STL of the remainder-plus-trend with period 168.

**Describe them with waves.** A periodic pattern of period $m$ is a sum of sines and cosines:

$$S_t = \sum_{k=1}^{K}\left(a_k \sin\frac{2\pi k t}{m} + b_k\cos\frac{2\pi k t}{m}\right) \tag{1}$$

Each pair is a **harmonic**. A smooth pattern needs few of them: far fewer numbers than $m$ seasonal values. The coefficients come from ordinary least squares, and periods that are not whole numbers (365.25) cost nothing.

## The picture

Two weeks of a **simulated** hourly load, with a daily and a weekly shape.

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

double[] y = Column<double>("hourly.csv", 1), t = Arange(1344);
NewFigure(9, 4.2); Plot(t[..336], y[..336], Gray, 1.2); XLabel("hour"); YLabel("load"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Fit on six weeks, forecast two. A constant plus $K_1$ daily and $K_2$ weekly harmonics.

```ndsharp
static T[] Waves<T>(T[] past, int h, int daily, int weekly) where T : IFloatingPointIeee754<T>
{
    T[] Row(int t)
    {
        var row = new List<T> { T.One };
        foreach (var (m, count) in new[] { (24, daily), (168, weekly) })
            for (int k = 1; k <= count; k++)
            {
                T angle = T.Tau * T.CreateChecked(k * (t % m)) / T.CreateChecked(m);
                if (m == 168 && k % 7 == 0) continue;   // already among the daily harmonics
                row.Add(T.Sin(angle)); row.Add(T.Cos(angle));
            }
        return row.ToArray();
    }
    int columns = Row(0).Length;
    var x = MathemaSharp.Arrays.NDArray<T>.Zeros(past.Length, columns);
    for (int i = 0; i < past.Length; i++) { T[] r = Row(i); for (int j = 0; j < columns; j++) x[i, j] = r[j]; }
    T[] beta = MathemaSharp.LinearAlgebra.MatrixAlgebra.LeastSquares<T>(x, past);
    return Enumerable.Range(past.Length, h).Select(i => Row(i).Zip(beta, (a, b) => a * b).Aggregate(T.Zero, (s, v) => s + v)).ToArray();
}
foreach (var (d, w) in new[] { (1, 0), (2, 0), (2, 6), (4, 13) })
    Console.WriteLine($"daily {d}, weekly {w,2}: MAE {Accuracy.Mae<double>(y[1008..], Waves(y[..1008], 336, d, w)):0.00}");
Console.WriteLine($"seasonal naive, one week: MAE {Accuracy.Mae<double>(y[1008..], ReferenceForecasts.SeasonalNaive<double>(y[..1008], 168, 336)):0.00}");
NewFigure(9, 4.2); Plot(t[1008..1176], y[1008..1176], Gray, 1.2, label: "data"); Plot(t[1008..1176], Waves(y[..1008], 168, 4, 13), Blue, 2, label: "harmonics"); Legend("upper right"); ShowFigure();
```

```text
daily 1, weekly  0: MAE 8.73
daily 2, weekly  0: MAE 8.54
daily 2, weekly  6: MAE 2.26
daily 4, weekly 13: MAE 2.03
seasonal naive, one week: MAE 2.38
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

The daily shape was built from two harmonics plus a constant: with no weekly shape, they reproduce it exactly.

```ndsharp
double[] day = Arange(240).Map(i => 100 + 20 * Math.Sin(2 * Math.PI * (i % 24 - 9) / 24) + 6 * Math.Sin(4 * Math.PI * (i % 24) / 24));
double gap = Waves(day[..192], 48, 2, 0).Zip(day[192..]).Max(p => Math.Abs(p.First - p.Second));
Console.WriteLine($"largest gap {gap:0.0e0}");
Check(gap < 1e-8, "two harmonics are enough");
```

```text
largest gap 8.5e-14
```

### Answer

Both periods go into the same least squares fit. With one daily harmonic the MAE is 8.73; adding the weekly waves brings it to 2.26, and (4, 13) to 2.03, below the 2.38 of the weekly seasonal naive.

## Limits

The shape is fixed and smooth: sharp steps, such as a machine switched on at eight, need many harmonics. Holidays need their own terms (8.8).

## Exercises

1. Why are harmonics 7, 14, … of the weekly period left out?
2. How many coefficients does (4, 13) use, against 168 seasonal values?

### Solutions

1. Their frequencies are daily ones ($168/7=24$): the columns would be repeated.
2. $1 + 8 + 24 = 33$ (13 weekly harmonics, one of them, the 7th, left out).

## Summary

- Several seasons: peel them, or add waves.
- Harmonics describe smooth patterns with few numbers.
