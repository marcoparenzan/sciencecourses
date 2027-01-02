# 9.2 Electric dipole radiation

**Question.** How much power does an oscillating dipole send away, and in which directions?

**You need:** 9.1, 7.7. **You get:** the dipole pattern and the fourth power of the frequency.

## The idea

A dipole $p_0\cos\omega t$ much smaller than the wavelength gives far away

$$E_\theta=-\frac{\mu_0p_0\omega^2}{4\pi}\frac{\sin\theta}{r}\cos\omega(t-r/c), \qquad \langle P\rangle=\frac{\mu_0p_0^2\omega^4}{12\pi c} \tag{1}$$

Nothing along the axis, most at the equator. The power grows as $\omega^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.DipoleFarField`, `DipolePower` and `LienardWiechert`.

```ndsharp
using MathemaSharp.Geometry;
using MathemaSharp.Electromagnetics;

// Short names for what every lesson uses. The equations themselves are in MathemaSharp.Electromagnetics.
static readonly double C0 = EmConstants<double>.C, Eps0 = EmConstants<double>.Epsilon0, Mu0 = EmConstants<double>.Mu0;
static readonly double Qe = EmConstants<double>.ElementaryCharge, Me = EmConstants<double>.ElectronMass, Mp = EmConstants<double>.ProtonMass;
static readonly double K = EmConstants<double>.Coulomb;
static Vector3<double> V(double x, double y, double z = 0) => new(x, y, z);
static double Dot(Vector3<double> a, Vector3<double> b) => Vector3<double>.Dot(a, b);
static Vector3<double> Cross(Vector3<double> a, Vector3<double> b) => Vector3<double>.Cross(a, b);

// Drawing. Arrows of the same length on a grid of the plane z = 0: the direction of the field.
void Arrows(Func<Vector3<double>, Vector3<double>> F, double half, int count = 13, string color = "#8c8c8c")
{
    double step = 2 * half / (count - 1);
    for (int i = 0; i < count; i++)
        for (int j = 0; j < count; j++)
        {
            double x = -half + i * step, y = -half + j * step;
            var f = F(V(x, y));
            double size = Math.Sqrt(f.X * f.X + f.Y * f.Y);
            if (!double.IsFinite(size) || size == 0) continue;
            double a = 0.75 * step / size;
            Arrow(a * f.X, a * f.Y, color, x - a * f.X / 2, y - a * f.Y / 2, width: 1);
        }
}
void FieldLine(Func<Vector3<double>, Vector3<double>> F, double x, double y, double half, string color = "#2a78d6", double sense = 1)
{
    var line = FieldLines.Trace(F, x, y, half, sense * half / 150);
    Plot(line.X, line.Y, color, 1.2);
}
void Dot2(double x, double y, string color = "#eb6834") => Polygon(
    Linspace(0, 2 * Math.PI, 25).Select(t => x + 0.07 * Math.Cos(t)).ToArray(),
    Linspace(0, 2 * Math.PI, 25).Select(t => y + 0.07 * Math.Sin(t)).ToArray(), color, 1);
void Frame(double half) { XLim(-half, half); YLim(-half, half); AxisEqual(); }
```

## The picture

The power pattern $\sin^2\theta$, axis of the dipole vertical.

```ndsharp
var th = Linspace(0, 2 * Math.PI, 361);
NewFigure(6, 6);
Plot(th.Select(a => Math.Pow(Math.Sin(a), 2) * Math.Sin(a)).ToArray(), th.Select(a => Math.Pow(Math.Sin(a), 2) * Math.Cos(a)).ToArray(), "#2a78d6", 2);
AxisEqual(); Title("power per solid angle");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

Integrate the Poynting flux of the far field over a large sphere. Then compare the far field with the exact one of the oscillating charge.

```ndsharp
double p0 = 1e-12, w = 2 * Math.PI * 1e9, r = 100, total = 0, h = Math.PI / 2000;
for (double th = h / 2; th < Math.PI; th += h)
{
    double e = Radiation.DipoleFarField(p0, w, r, th, r / C0);
    total += e * e / (2 * Mu0 * C0) * 2 * Math.PI * r * r * Math.Sin(th) * h;
}
Console.WriteLine($"flux {total * 1e6:0.0000} uW, formula {Radiation.DipolePower(p0, w) * 1e6:0.0000} uW");
Check(Math.Abs(total / Radiation.DipolePower(p0, w) - 1) < 1e-5, "total power");
```

```text
flux 173291.6018 uW, formula 173291.6018 uW
```

The sky: blue light has a higher frequency than red, and air molecules are small dipoles driven by sunlight.

```ndsharp
Console.WriteLine($"450 nm scatters {Radiation.DipolePower(p0, 2 * Math.PI * C0 / 450e-9) / Radiation.DipolePower(p0, 2 * Math.PI * C0 / 700e-9):0.0} times as much as 700 nm");
```

```text
450 nm scatters 5.9 times as much as 700 nm
```

### Answer

$\mu_0p_0^2\omega^4/12\pi c$, mostly sideways and none along the axis. The $\omega^4$ makes the sky blue.

## Limits

Dipole much smaller than the wavelength, observer much farther than the wavelength. A long antenna needs the next lesson.

## Exercises

1. Why is the light of the sky polarised?
2. How does the power change if $\omega$ doubles?

### Solutions

1. At 90° from the Sun a dipole driven across the line of sight radiates one polarisation.
2. Sixteen times.

## Summary

- $\sin^2\theta$ pattern.
- $P\propto p_0^2\omega^4$.
