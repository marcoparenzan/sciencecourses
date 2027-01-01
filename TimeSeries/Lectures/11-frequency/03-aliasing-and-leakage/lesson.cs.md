# 11.3 Two traps: aliasing and leakage

**Question.** Can a periodogram show a period that does not exist?

**You need:** 11.2, 1.12. **You get:** two ways a periodogram misleads, and what to do.

## The idea

**Aliasing.** Sampling can only show frequencies up to 0.5 cycles per sample, the **Nyquist** frequency. A faster wave is not lost: it appears disguised as a slow one,

$$\cos 2\pi f t = \cos 2\pi (1-f) t \quad\text{for every whole } t \tag{1}$$

Once the samples are taken nothing can tell the two apart. The remedy comes **before** sampling: sample faster, or average (filter) the signal before picking values.

**Leakage.** The Fourier frequencies are $j/n$. A wave whose frequency falls **between** two of them spreads its power over many ordinates, because the sample cuts it in the middle of a cycle. A **taper** softens the two ends; the Hann window is

$$w_t = \tfrac12\left(1-\cos\frac{2\pi t}{n}\right) \tag{2}$$

It lowers the far leakage greatly and widens the main peak a little.

## The picture

A wave of 0.9 cycles per sample, and the wave of 0.1 that passes through the same samples.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] fine = Arange(801).Map(i => i / 40.0);
double[] whole = Arange(21);
NewFigure(9, 3.6);
Plot(fine, fine.Map(t => Math.Cos(Math.Tau * 0.9 * t)), Gray, 1);
Plot(fine, fine.Map(t => Math.Cos(Math.Tau * 0.1 * t)), Orange, 1.5);
Bar(whole, whole.Map(t => Math.Cos(Math.Tau * 0.9 * t)), color: Blue, width: 0.12);
XLabel("t"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

A strong wave that does not fit the sample (10.5 cycles in 100 values) and a wave a hundred times weaker in amplitude at frequency 0.3. Periodogram without and with the Hann window, on a logarithmic scale.

```ndsharp
static void Leak<T>() where T : IFloatingPointIeee754<T>, IMinMaxValue<T>
{
    T[] y = Enumerable.Range(0, 100).Select(t => T.Cos(T.Tau * T.CreateChecked(105 * t % 1000) / T.CreateChecked(1000))
        + T.Cos(T.Tau * T.CreateChecked(30 * t % 100) / T.CreateChecked(100)) / T.CreateChecked(100)).ToArray();
    var plain = Spectrum.Periodogram<T>(y);
    var tapered = Spectrum.Periodogram<T>(y, true);
    // How far the weak wave stands above its neighbours, 5 bins away.
    static double Contrast(SpectrumEstimate<T> p) => double.CreateChecked(p.Power[29] / p.Power[24]);
    Console.WriteLine($"{typeof(T).Name,-9} weak wave over its neighbourhood: plain {Contrast(plain):0.0}, Hann {Contrast(tapered):0.0}");
}
Leak<double>(); Leak<Decimal64>();
double[] two = Arange(100).Map(t => Math.Cos(Math.Tau * 0.105 * t) + 0.01 * Math.Cos(Math.Tau * 0.3 * t));
var p0 = Spectrum.Periodogram<double>(two);
var p1 = Spectrum.Periodogram<double>(two, true);
NewFigure(9, 4.2);
Plot(p0.Frequency, p0.Power.Map(v => Math.Log10(v + 1e-12)), Blue, 1.2);
Plot(p1.Frequency, p1.Power.Map(v => Math.Log10(v + 1e-12)), Orange, 1.5);
XLabel("frequency"); YLabel("log10 power"); ShowFigure();
```

```text
Double    weak wave over its neighbourhood: plain 1.2, Hann 8176.6
Decimal64 weak wave over its neighbourhood: plain 1.2, Hann 8176.6
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

Equation (1), sample by sample.

```ndsharp
double worst = Arange(1000).Map(t => Math.Abs(Math.Cos(Math.Tau * 0.9 * t) - Math.Cos(Math.Tau * 0.1 * t))).Max();
Console.WriteLine($"largest difference between the two sampled waves: {worst:0.0e+0}");
Check(worst < 1e-9, "the samples are the same");
```

```text
largest difference between the two sampled waves: 6.5e-13
```

### Answer

Yes. A wave of 0.9 cycles per sample gives **exactly** the samples of a wave of 0.1. The second trap hides real periods: next to a strong wave that does not fit the sample, a weak one stands only 1.2 times above its neighbourhood; after the Hann window it stands about 8000 times above.

## Limits

A taper throws away part of the information at the two ends. No window separates two periods closer than about $1/n$: only a longer sample does.

## Exercises

1. A machine vibrates at 70 Hz and is sampled at 100 Hz. At which frequency does the peak appear?
2. Meter readings are taken every day at noon. What happens to the daily cycle?

### Solutions

1. At $100 - 70 = 30$ Hz.
2. It disappears: every sample is taken at the same phase, so the cycle is folded onto frequency zero.

## Summary

- Waves faster than half the sampling rate pose as slow ones.
- A taper reduces leakage; only length improves resolution.
