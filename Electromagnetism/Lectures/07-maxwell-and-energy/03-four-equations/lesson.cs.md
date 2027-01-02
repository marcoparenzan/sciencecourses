# 7.3 The four equations together

**Question.** Can one solution be checked against all four equations at once?

**You need:** 2.3, 5.2, 6.2, 7.2. **You get:** Maxwell's equations verified on a wave in empty space.

## The idea

In empty space ($\rho=0$, $\vec J=0$):

$$\nabla\cdot\vec E=0,\quad\nabla\cdot\vec B=0,\quad\nabla\times\vec E=-\frac{\partial\vec B}{\partial t},\quad\nabla\times\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

A candidate solution, a wave travelling along $x$:

$$\vec E = E_0\cos(kx-\omega t)\,\hat y,\qquad\vec B=\frac{E_0}{c}\cos(kx-\omega t)\,\hat z,\qquad\omega = ck \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.Residuals(E, B, rho, J, p, t, dx, dt)` returns how much each of the four equations is violated; `Fields.PlaneWave` is (2).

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

$E_y$ and $cB_z$ along $x$, at two times ($\lambda = 2\pi$ m).

```ndsharp
var wave = Fields.PlaneWave(1.0, 1.0);
var x = Linspace(0, 4 * Math.PI, 241);
NewFigure(8, 4);
Plot(x, x.Select(v => wave.E(V(v, 0), 0).Y).ToArray(), "#2a78d6", 2, label: "t = 0");
Plot(x, x.Select(v => wave.E(V(v, 0), 1.2 / C0).Y).ToArray(), "#eb6834", 2, label: "t = 4 ns");
XLabel("x (m)"); YLabel("E_y / E0 = c B_z / E0"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

At one point and time: the two divergences, and each curl beside its time derivative. $k = 1$ rad/m, $E_0 = 1$ V/m.

```ndsharp
var at = V(0.7, 0.2, -0.4);
double time = 2e-9, dt = 1e-5 / C0;
var left = Maxwell.Residuals(wave.E, wave.B, 0, V(0, 0), at, time, 1e-5, dt);
var curlE = VectorCalculus.Curl(Fields.At(wave.E, time), at);
Console.WriteLine($"div E = {Math.Abs(left.GaussE):0.000000}, div B = {Math.Abs(left.GaussB):0.000000}");
Console.WriteLine($"(curl E)z = {curlE.Z:0.000000}");
Console.WriteLine($"curl E + dB/dt = {left.Faraday.Length:0.000000}, c (curl B - mu0 eps0 dE/dt) = {left.Ampere.Length * C0:0.000000}");
```

```text
div E = 0.000000, div B = 0.000000
(curl E)z = -0.100246
curl E + dB/dt = 0.000000, c (curl B - mu0 eps0 dE/dt) = 0.000000
```

## Check

The speed in (2) is not free: $c = 1/\sqrt{\mu_0\varepsilon_0}$.

```ndsharp
Console.WriteLine($"1 / sqrt(mu0 eps0) = {Waves.Speed(Mu0, Eps0):0} m/s");
Check(left.Faraday.Length < 1e-8 && left.Ampere.Length * C0 < 1e-6, "Faraday and Ampere-Maxwell");
```

```text
1 / sqrt(mu0 eps0) = 299792458 m/s
```

### Answer

The wave (2) satisfies all four equations: both divergences are zero, and each curl equals its time derivative, provided the speed is $1/\sqrt{\mu_0\varepsilon_0}$. Measured constants of electricity and magnetism give the speed of light.

## Limits

One example verifies that it is a solution, not that the equations are right: that is what experiments do. A true plane wave fills all space, which no source makes.

## Exercises

1. What must change in (2) for the wave to travel towards $-x$?
2. Frequency of the wave with $k = 1$ rad/m?

### Solutions

1. $\cos(kx+\omega t)$ and $\vec B$ of opposite sign.
2. $f = ck/2\pi \approx 47.7$ MHz.

## Summary

- Four equations, two with sources, two with time derivatives.
- In empty space they support waves at speed $c$.
