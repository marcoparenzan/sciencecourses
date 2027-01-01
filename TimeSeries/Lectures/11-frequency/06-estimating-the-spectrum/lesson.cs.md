# 11.6 Estimating the spectrum

**Question.** More data should give a better picture. Why does the periodogram stay just as ragged?

**You need:** 11.5, 3.8. **You get:** two estimates of a spectrum that are usable.

## The idea

Each ordinate is a sum of two squared terms: its standard deviation is **as large as its mean**, whatever the length of the sample. More data give more ordinates, closer together, not better ones. The periodogram is not a consistent estimate of the spectrum.

Two remedies:

**Smoothing** (Daniell): average the $2m+1$ neighbouring ordinates,

$$\hat S(f_j) = \frac{1}{2m+1}\sum_{k=-m}^{m} I(f_{j+k}) \tag{1}$$

The variance falls by about $2m+1$; peaks become wider. With $m$ growing slowly with $n$ the estimate converges.

**A model**: fit an AR($p$) by Yule-Walker (3.8) and take its spectrum (11.5). Smooth and sharp when the model is right, misleading when $p$ is too small.

## The picture

The periodogram of the **simulated** AR(2) series from the first 128 values and from all 512: more points, the same raggedness.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] y = Column<double>("cycle.csv", 1);
NewFigure(9, 6); int panel = 1;
foreach (var n in new[] { 128, 512 })
{
    var p = Spectrum.Periodogram<double>(y[..n]);
    Subplot(2, 1, panel++); Plot(p.Frequency, p.Power, Blue, 1); Plot(p.Frequency, Spectrum.Arma<double>([1.5, -0.75], [], 1.0, p.Frequency), Gray, 1.5); Title($"n = {n}");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Both remedies, with their distance from the true spectrum (mean of the squared difference of the logarithms).

```ndsharp
static void Estimates<T>() where T : IFloatingPointIeee754<T>, IMinMaxValue<T>
{
    T[] y = Column<T>("cycle.csv", 1);
    var p = Spectrum.Periodogram<T>(y);
    T[] truth = Spectrum.Arma<T>([T.CreateChecked(1.5), T.CreateChecked(-0.75)], [], T.One, p.Frequency);
    double Distance(T[] s) => s.Zip(truth, (a, b) => Math.Pow(Math.Log(double.CreateChecked(a / b)), 2)).Average();
    Console.Write($"{typeof(T).Name,-9} periodogram {Distance(p.Power):0.00}");
    foreach (var m in new[] { 2, 6, 20 }) Console.Write($", Daniell m={m}: {Distance(Spectrum.Daniell<T>(p.Power, m)):0.00}");
    var ar = ArModel.FitYuleWalker<T>(y, 2);
    Console.WriteLine($", AR(2): {Distance(Spectrum.Arma<T>(ar.Phi, [], ar.InnovationVariance, p.Frequency)):0.00}");
}
Estimates<double>(); Estimates<Decimal64>();
var raw = Spectrum.Periodogram<double>(y);
var model = ArModel.FitYuleWalker<double>(y, 2);
NewFigure(9, 4.2);
Plot(raw.Frequency, Spectrum.Arma<double>([1.5, -0.75], [], 1.0, raw.Frequency), Gray, 2.5);
Plot(raw.Frequency, Spectrum.Daniell<double>(raw.Power, 6), Blue, 1.5);
Plot(raw.Frequency, Spectrum.Arma<double>(model.Phi, [], model.InnovationVariance, raw.Frequency), Orange, 1.5);
XLabel("frequency"); YLabel("power"); ShowFigure();
```

```text
Double    periodogram 1.99, Daniell m=2: 0.25, Daniell m=6: 0.11, Daniell m=20: 0.04, AR(2): 0.00
Decimal64 periodogram 1.99, Daniell m=2: 0.25, Daniell m=6: 0.11, Daniell m=20: 0.04, AR(2): 0.00
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

The claim on the variance: over many simulated series, the standard deviation of one ordinate divided by its mean, before and after smoothing with $m = 4$.

```ndsharp
var random = new Random(8);
var raws = new List<double>(); var smooth = new List<double>();
for (int i = 0; i < 400; i++)
{
    double[] e = Enumerable.Range(0, 256).Select(_ => Simulation.StandardNormal(random)).ToArray();
    var p = Spectrum.Periodogram<double>(e);
    raws.Add(p.Power[40]); smooth.Add(Spectrum.Daniell<double>(p.Power, 4)[40]);
}
static double Ratio(List<double> v) => Math.Sqrt(v.Average(x => (x - v.Average()) * (x - v.Average()))) / v.Average();
Console.WriteLine($"sd / mean: one ordinate {Ratio(raws):0.00}, mean of nine {Ratio(smooth):0.00} (expected 1 and {1 / Math.Sqrt(9):0.00})");
Check(Math.Abs(Ratio(raws) - 1) < 0.2 && Math.Abs(Ratio(smooth) - 1.0 / 3) < 0.1, "variance falls with the number of ordinates");
```

```text
sd / mean: one ordinate 0.99, mean of nine 0.34 (expected 1 and 0.33)
```

### Answer

Because more data add ordinates without improving any of them: over 400 simulations the standard deviation of one ordinate is as large as its mean (0.99). Averaging nine brings the ratio to 0.34. On this series the distance from the true spectrum falls from 1.99 for the periodogram to 0.11 with $m = 6$ and 0.04 with $m = 20$. The AR(2) estimate is almost exact (0.00): the data really come from an AR(2), which in practice nobody promises.

## Limits

The choice of $m$ (or of $p$) is a trade between noise and detail, and there is no free choice: show two values. A sharp spectral line is spread by smoothing; look for periods in the raw periodogram and for shapes in the smoothed one.

## Exercises

1. The periodogram of a very long series: is it smoother?
2. Which estimate would show two close peaks better?

### Solutions

1. No: finer, and just as ragged.
2. A smoothing with a small $m$, or the raw periodogram.

## Summary

- The periodogram does not converge.
- Smooth it, or take the spectrum of a fitted model.
