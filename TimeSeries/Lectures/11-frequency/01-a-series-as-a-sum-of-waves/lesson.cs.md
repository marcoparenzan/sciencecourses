# 11.1 A series as a sum of waves

**Question.** Can any series be written as a sum of regular waves, and what does each wave tell?

**You need:** 1.3, 5.7. **You get:** a series rewritten as cosines and sines.

## The idea

So far a series was looked at **sample after sample**: what does today say about tomorrow. The **frequency domain** asks a different question: how much of the movement happens in slow waves, how much in fast ones.

A wave with **frequency** $f$ (cycles per sample) and **period** $1/f$ is $a\cos 2\pi f t + b\sin 2\pi f t$. Its amplitude is $\sqrt{a^2+b^2}$.

With $n$ samples, take the **Fourier frequencies** $f_j = j/n$. The waves at these frequencies are orthogonal, so each coefficient is found on its own:

$$a_j = \frac{2}{n}\sum_{t=0}^{n-1} y_t\cos 2\pi f_j t, \qquad b_j = \frac{2}{n}\sum_{t=0}^{n-1} y_t\sin 2\pi f_j t \tag{1}$$

and for odd $n$ the series is rebuilt **exactly** from its mean and $(n-1)/2$ waves:

$$y_t = \bar y + \sum_{j=1}^{(n-1)/2}\left(a_j\cos 2\pi f_j t + b_j\sin 2\pi f_j t\right) \tag{2}$$

The sum of squares splits in the same way (Parseval): $\sum (y_t-\bar y)^2 = \frac n2\sum_j (a_j^2+b_j^2)$. The highest frequency, 0.5, is one cycle every two samples: nothing faster can be seen.

## The picture

**Simulated**: two waves (period 24, amplitude 3; period 6, amplitude 1.5) in noise. 239 samples, to have an odd number.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("waves.csv", 1)[..239];
NewFigure(9, 3.6); Plot(Arange(y.Length), y, Gray, 1); XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Equation (1) at every Fourier frequency, then the amplitude against the frequency.

```ndsharp
static (T[] A, T[] B) Waves<T>(T[] y) where T : IFloatingPointIeee754<T>
{
    int n = y.Length, half = (n - 1) / 2;
    var a = new T[half]; var b = new T[half];
    for (int j = 1; j <= half; j++)
        for (int t = 0; t < n; t++)
        {
            // (j·t mod n) keeps the angle small, also for the short types.
            T angle = T.Tau * T.CreateChecked(j * t % n) / T.CreateChecked(n);
            a[j - 1] += T.CreateChecked(2) / T.CreateChecked(n) * y[t] * T.Cos(angle);
            b[j - 1] += T.CreateChecked(2) / T.CreateChecked(n) * y[t] * T.Sin(angle);
        }
    return (a, b);
}
var (a, b) = Waves(y);
double[] amplitude = a.Zip(b, (u, v) => Math.Sqrt(u * u + v * v)).ToArray();
double[] frequency = Arange(a.Length).Map(j => (j + 1.0) / y.Length);
NewFigure(9, 3.6); Bar(frequency, amplitude, color: Blue, width: 0.003); XLabel("frequency, cycles per sample"); YLabel("amplitude"); ShowFigure();
foreach (var j in Enumerable.Range(0, a.Length).OrderByDescending(j => amplitude[j]).Take(3))
    Console.WriteLine($"period {1 / frequency[j],6:0.00}  amplitude {amplitude[j]:0.00}");
```

![Figure 2](lesson.cs_images/cell-006-1.png)

```text
period  23.90  amplitude 2.60
period   5.98  amplitude 1.43
period  10.86  amplitude 0.55
```

## Check

Rebuild the series with equation (2), and compare the two sides of Parseval. Then the same check in a decimal type.

```ndsharp
static void Rebuild<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("waves.csv", 1)[..239];
    var (a, b) = Waves(y);
    int n = y.Length;
    T mean = SeriesStatistics.Mean<T>(y), worst = T.Zero, squares = T.Zero, waves = T.Zero;
    for (int t = 0; t < n; t++)
    {
        T value = mean;
        for (int j = 1; j <= a.Length; j++)
        {
            T angle = T.Tau * T.CreateChecked(j * t % n) / T.CreateChecked(n);
            value += a[j - 1] * T.Cos(angle) + b[j - 1] * T.Sin(angle);
        }
        worst = T.Max(worst, T.Abs(value - y[t]));
        squares += (y[t] - mean) * (y[t] - mean);
    }
    for (int j = 0; j < a.Length; j++) waves += T.CreateChecked(n) / T.CreateChecked(2) * (a[j] * a[j] + b[j] * b[j]);
    Console.WriteLine($"{typeof(T).Name,-9} largest error {double.CreateChecked(worst):0.0e+0}; sum of squares {double.CreateChecked(squares):0.00}, from the waves {double.CreateChecked(waves):0.00}");
    Check(double.CreateChecked(worst) < 1e-2, "the waves rebuild the series");
}
Rebuild<double>(); Rebuild<Decimal64>();
```

```text
Double    largest error 1.3e-13; sum of squares 2003.70, from the waves 2003.70
Decimal64 largest error 1.6e-13; sum of squares 2003.70, from the waves 2003.70
```

### Answer

Yes. Here 119 waves and the mean rebuild the 239 values to within rounding, and their squares add up to the same 2003.70. Two waves stand out, at periods 23.9 and 5.98 with amplitudes 2.60 and 1.43: the recipe used 24 and 6, with 3 and 1.5. With 239 samples no Fourier frequency is exactly 1/24, and the noise moves the amplitudes. All the others are small.

## Limits

The Fourier frequencies depend on the length of the sample: a period that does not divide $n$ is shared between neighbouring waves (11.3). An exact rebuilding is a change of coordinates, not a model: it has as many numbers as the data.

## Exercises

1. Which frequency and period has the wave $j = 5$ with $n = 240$?
2. Why can a period of 1.5 samples not be seen?

### Solutions

1. $f = 5/240$, a period of 48 samples.
2. It is faster than one cycle every two samples, so it appears as a slower wave (11.3).

## Summary

- A series is a sum of waves at the Fourier frequencies.
- The sum of squares splits among the waves.
