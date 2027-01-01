# 11.7 What filters do

**Question.** A moving average "removes the season", differencing "removes the trend". What else do they remove or add?

**You need:** 11.5, 3.5, 5.1. **You get:** moving average and differencing seen in frequency.

## The idea

A **linear filter** $x_t = \sum_k w_k y_{t-k}$ multiplies the spectrum by its **squared gain**:

$$S_x(f) = |H(f)|^2\, S_y(f), \qquad H(f) = \sum_k w_k e^{-2\pi i f k} \tag{1}$$

Every filter is a rule on which frequencies pass.

| Filter | $\lvert H(f)\rvert^2$ | Effect |
|---|---|---|
| Moving average of $m$ | $\left(\dfrac{\sin \pi f m}{m\sin\pi f}\right)^2$ | low-pass; zero at $f = k/m$ |
| Difference $1-B$ | $4\sin^2 \pi f$ | high-pass; zero at $0$, **times 4** at $0.5$ |
| Seasonal difference $1-B^m$ | $4\sin^2 \pi f m$ | zero at $0$ and at every $k/m$ |

## The picture

The three gains, for $m = 12$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] f = Arange(500).Map(i => (i + 1) / 1000.0);
var gains = new (string Name, Func<double, double> Gain)[] {
    ("moving average of 12", v => Math.Pow(Math.Sin(Math.PI * v * 12) / (12 * Math.Sin(Math.PI * v)), 2)),
    ("difference", v => 4 * Math.Pow(Math.Sin(Math.PI * v), 2)),
    ("seasonal difference, 12", v => 4 * Math.Pow(Math.Sin(Math.PI * v * 12), 2)) };
NewFigure(9, 7.5);
for (int i = 0; i < 3; i++) { Subplot(3, 1, i + 1); Plot(f, f.Map(gains[i].Gain), Blue, 1.5); Title(gains[i].Name); }
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Twelve years of **simulated** monthly values, and what is left after a seasonal difference.

```ndsharp
double[] y = Column<double>("season.csv", 1);
double[] d = SeriesStatistics.Difference<double>(y, 12);
var before = Spectrum.Periodogram<double>(y);
var after = Spectrum.Periodogram<double>(d);
NewFigure(9, 6);
Subplot(2, 1, 1); Plot(before.Frequency, before.Power, Blue, 1.2); Title("series: trend at low frequency, season at 1/12");
Subplot(2, 1, 2); Plot(after.Frequency, after.Power, Orange, 1.2); Title("after the seasonal difference"); XLabel("frequency");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

Equation (1) on a pure wave: the ratio of the amplitudes after and before a filter must be the gain.

```ndsharp
static void Gain<T>() where T : IFloatingPointIeee754<T>
{
    // Frequency 5/60, one cycle every 12 samples; the average of 4 has gain (sin 4πf / 4 sin πf)².
    T[] wave = Enumerable.Range(0, 72).Select(t => T.Cos(T.Tau * T.CreateChecked(t % 12) / T.CreateChecked(12))).ToArray();
    T[] average = Enumerable.Range(3, 69).Select(t => (wave[t] + wave[t - 1] + wave[t - 2] + wave[t - 3]) / T.CreateChecked(4)).ToArray();
    T measured = average[..60].Select(v => v * v).Aggregate(T.Zero, (a, b) => a + b) / wave[..60].Select(v => v * v).Aggregate(T.Zero, (a, b) => a + b);
    T angle = T.Pi / T.CreateChecked(12);
    T gain = T.Sin(T.CreateChecked(4) * angle) / (T.CreateChecked(4) * T.Sin(angle));
    Console.WriteLine($"{typeof(T).Name,-9} squared gain: measured {double.CreateChecked(measured):0.0000}, formula {double.CreateChecked(gain * gain):0.0000}");
    Check(double.CreateChecked(T.Abs(measured - gain * gain)) < 1e-3, "measured gain is the formula");
}
Gain<double>(); Gain<Decimal64>();
```

```text
Double    squared gain: measured 0.6998, formula 0.6998
Decimal64 squared gain: measured 0.6998, formula 0.6998
```

### Answer

Each filter keeps some frequencies and removes others. The seasonal difference removes the peaks at 1/12 and its multiples together with most of the trend, and lifts the frequencies in between up to four times. The measured gain of a 4-point average on a wave of period 12 is 0.6998, the same as the formula.

## Limits

A filter changes the memory of the noise too: differencing white noise gives an MA(1) with $\theta=-1$, and a moving average creates slow waves that were not in the data (Slutsky, 1927). Do not look for cycles in a smoothed series.

## Exercises

1. By how much does one difference multiply the variance of white noise?
2. Which frequencies does the average of 7 daily values remove completely?

### Solutions

1. By 2: $\mathrm{Var}(e_t - e_{t-1}) = 2\sigma^2$.
2. $f = 1/7, 2/7, 3/7$: the weekly cycle and its harmonics.

## Summary

- A filter multiplies the spectrum by its squared gain.
- Averaging passes slow waves, differencing fast ones.
