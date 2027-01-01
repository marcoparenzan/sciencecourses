# 11.2 The periodogram

**Question.** Which periods hide in a series, including one too weak to see by eye?

**You need:** 11.1. **You get:** the chart that shows at which periods a series moves.

## The idea

The share of the sum of squares carried by the wave $j$ is the **periodogram** (Schuster, 1898):

$$I(f_j) = \frac{n}{4}\left(a_j^2+b_j^2\right) = \frac1n\left|\sum_{t=0}^{n-1}(y_t-\bar y)\,e^{-2\pi i f_j t}\right|^2 \tag{1}$$

The right-hand side is a **discrete Fourier transform**, computed by the **FFT** in $n\log n$ operations instead of $n^2$.

A periodic component of amplitude $A$ gathers in one ordinate, of height about $nA^2/4$: it **grows with the length** of the sample. Noise of variance $\sigma^2$ spreads over all frequencies, at an average height $\sigma^2$, which **does not grow**. A long enough sample makes any true period stand out.

## The picture

The second series holds a wave of period 10 whose amplitude, 0.7, is less than half the standard deviation of the noise (1.5).

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("faint.csv", 1);
NewFigure(9, 3.6); Plot(Arange(y.Length), y, Gray, 1); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

The periodogram of both series.

```ndsharp
var first = Spectrum.Periodogram<double>(Column<double>("waves.csv", 1));
var second = Spectrum.Periodogram<double>(y);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(first.Frequency, first.Power, Blue, 1.2); Title("two waves"); YLabel("power");
Subplot(2, 1, 2); Plot(second.Frequency, second.Power, Blue, 1.2); Title("faint wave"); XLabel("frequency"); YLabel("power");
ShowFigure();
static void Peaks(string name, SpectrumEstimate<double> p, int count)
{
    foreach (var j in Enumerable.Range(0, p.Power.Length).OrderByDescending(j => p.Power[j]).Take(count))
        Console.WriteLine($"{name}: period {1 / p.Frequency[j],6:0.00}  power {p.Power[j]:0.0}");
}
Peaks("two waves", first, 2); Peaks("faint", second, 3);
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
two waves: period  24.00  power 411.2
two waves: period   6.00  power 130.1
faint: period  10.00  power 43.5
faint: period   6.98  power 13.2
faint: period   3.95  power 11.9
```

## Check

The FFT against the plain sum of equation (1), and the expected height of the peak, $nA^2/4 = 300 \times 0.49/4 \approx 37$.

```ndsharp
static void Direct<T>() where T : IFloatingPointIeee754<T>, IMinMaxValue<T>
{
    T[] y = Column<T>("faint.csv", 1);
    int n = y.Length, j = 30;
    T mean = SeriesStatistics.Mean<T>(y), c = T.Zero, s = T.Zero;
    for (int t = 0; t < n; t++)
    {
        T angle = T.Tau * T.CreateChecked(j * t % n) / T.CreateChecked(n);
        c += (y[t] - mean) * T.Cos(angle);
        s += (y[t] - mean) * T.Sin(angle);
    }
    T sum = (c * c + s * s) / T.CreateChecked(n);
    T fast = Spectrum.Periodogram<T>(y).Power[j - 1];
    Console.WriteLine($"{typeof(T).Name,-9} period 10: sum {double.CreateChecked(sum):0.000}, FFT {double.CreateChecked(fast):0.000}");
    Check(double.CreateChecked(T.Abs(sum - fast)) < 1e-2, "sum and FFT agree");
}
Direct<double>(); Direct<Decimal64>();
```

```text
Double    period 10: sum 43.459, FFT 43.459
Decimal64 period 10: sum 43.459, FFT 43.459
```

### Answer

The periodogram shows periods 24 and 6 in the first series. In the second, where the eye sees only noise, the tallest ordinate is at period **10.00**, with power 43.5, about what the recipe predicts (37) and more than three times the next one (13.2). The FFT and the plain sum agree, also in `Decimal64`.

## Limits

The height of one ordinate is a very noisy number (11.6), and among a hundred ordinates of pure noise some are tall by chance. A peak is a suspicion until it is tested (11.4).

## Exercises

1. The sample becomes four times longer. What happens to the height of the peak and of the noise?
2. Why is the mean removed before the transform?

### Solutions

1. The peak grows about four times; the noise keeps the same average height.
2. It would appear as a huge ordinate at frequency zero and hide the slow waves near it.

## Summary

- The periodogram shows the power at each frequency.
- A true period grows with the sample, noise does not.
