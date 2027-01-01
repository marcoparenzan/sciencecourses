# 11.5 The spectrum of a process

**Question.** A series has cycles of irregular length, with no fixed period. What does it look like in frequency?

**You need:** 11.2, 3.7, 7.1. **You get:** the shape of AR and MA models in frequency.

## The idea

A model has a spectrum too: the **spectral density**, the average of the periodogram over all the series the model can produce. It is the Fourier transform of the autocovariances,

$$S(f) = \gamma_0 + 2\sum_{k\ge1}\gamma_k\cos 2\pi f k \tag{1}$$

so it holds the same information as the ACF, seen from another side. For an ARMA with noise variance $\sigma^2$

$$S(f) = \sigma^2\,\frac{\left|1+\sum_j\theta_j e^{-2\pi i f j}\right|^2}{\left|1-\sum_i\phi_i e^{-2\pi i f i}\right|^2} \tag{2}$$

- White noise is **flat**.
- AR(1) with $\phi>0$ piles power at **low** frequencies; with $\phi<0$ at high ones.
- AR(2) can have a **broad peak**: a cycle that keeps changing length. For $\phi_2<0$ it is at $\cos 2\pi f^* = \phi_1(\phi_2-1)/(4\phi_2)$.

## The picture

Four models, four shapes.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] f = Arange(251).Map(i => i / 500.0);
var models = new (string Name, double[] Phi, double[] Theta)[] { ("AR(1) 0.8", [0.8], []), ("AR(1) -0.8", [-0.8], []), ("MA(1) 0.8", [], [0.8]), ("AR(2) 1.5, -0.75", [1.5, -0.75], []) };
NewFigure(9, 6);
for (int i = 0; i < models.Length; i++)
{
    Subplot(2, 2, i + 1); Plot(f, Spectrum.Arma<double>(models[i].Phi, models[i].Theta, 1.0, f), Blue, 1.5); Title(models[i].Name);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

A **simulated** AR(2) series: its periodogram, and the spectrum of the model that made it.

```ndsharp
static void Peak<T>() where T : IFloatingPointIeee754<T>
{
    T phi1 = T.CreateChecked(1.5), phi2 = T.CreateChecked(-0.75);
    T f = T.Acos(phi1 * (phi2 - T.One) / (T.CreateChecked(4) * phi2)) / T.Tau;
    var s = Spectrum.Arma<T>([phi1, phi2], [], T.One, [f]);
    Console.WriteLine($"{typeof(T).Name,-9} peak at frequency {double.CreateChecked(f):0.0000}, period {double.CreateChecked(T.One / f):0.0}, height {double.CreateChecked(s[0]):0.0}");
}
Peak<double>(); Peak<Decimal64>();
var p = Spectrum.Periodogram<double>(Column<double>("cycle.csv", 1));
NewFigure(9, 4);
Plot(p.Frequency, p.Power, Gray, 1); Plot(p.Frequency, Spectrum.Arma<double>([1.5, -0.75], [], 1.0, p.Frequency), Blue, 2);
XLabel("frequency"); YLabel("power"); ShowFigure();
```

```text
Double    peak at frequency 0.0804, period 12.4, height 64.0
Decimal64 peak at frequency 0.0804, period 12.4, height 64.0
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

The average of the spectrum over all frequencies is the variance of the series: compare equation (2) with the variance of an AR(2), $\gamma_0 = \dfrac{(1-\phi_2)\,\sigma^2}{(1+\phi_2)\left((1-\phi_2)^2-\phi_1^2\right)}$.

```ndsharp
double[] grid = Arange(2000).Map(i => (i + 0.5) / 4000.0);
double average = Spectrum.Arma<double>([1.5, -0.75], [], 1.0, grid).Average();
double exact = 1.75 / (0.25 * (1.75 * 1.75 - 1.5 * 1.5));
Console.WriteLine($"average of the spectrum {average:0.000}, variance by the formula {exact:0.000}");
Check(Math.Abs(average - exact) < 1e-6, "the area is the variance");
```

```text
average of the spectrum 8.615, variance by the formula 8.615
```

### Answer

Like a broad hill, not a spike. This AR(2) has its peak at frequency 0.0804, a period of about 12.4 samples, with power spread around it: cycles of varying length. The area under the spectrum equals the variance, 8.615, by both computations.

## Limits

Equation (2) needs a stationary model. With a unit root the spectrum grows without bound near frequency zero: difference first.

## Exercises

1. Which frequency has the largest power in an AR(1) with $\phi = -0.8$?
2. Where does $1 + B$ (an MA(1) with $\theta = 1$) have no power at all?

### Solutions

1. 0.5, the fastest.
2. At $f = 0.5$: the gain of $1+B$ there is zero.

## Summary

- A model has a spectrum, the ACF in another form.
- A broad peak means cycles without a fixed period.
