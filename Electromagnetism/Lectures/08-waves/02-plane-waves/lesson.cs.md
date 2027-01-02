# 8.2 Plane waves: energy and polarisation

**Question.** How strong are the fields of sunlight, and what is polarisation?

**You need:** 7.7, 8.1. **You get:** the relations between E, B, intensity and polarisation.

## The idea

In a plane wave $\vec E$, $\vec B$ and the direction of travel $\hat k$ are mutually perpendicular, and

$$B = \frac Ec,\qquad\vec S = \frac{\vec E\times\vec B}{\mu_0},\qquad I = \langle S\rangle = \frac{\varepsilon_0cE_0^2}{2} \tag{1}$$

**Polarisation** is the path of the tip of $\vec E$ at a fixed point. With $E_y = a\cos\omega t$ and $E_z = b\cos(\omega t-\delta)$: a line if $\delta=0$, a circle if $\delta = 90°$ and $a=b$, otherwise an ellipse.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Intensity`, `Amplitude` and `RadiationPressure` are (1); `FieldEnergy.Poynting` and `Density` check them.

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

The tip of $\vec E$ seen looking along the direction of travel.

```ndsharp
var wt = Linspace(0, 2 * Math.PI, 181);
var deltas = new[] { 0.0, 45, 90 };
var names = new[] { "linear", "elliptic", "circular" };
NewFigure(10, 3.6);
for (int k = 0; k < 3; k++)
{
    double d = deltas[k] * Math.PI / 180;
    Subplot(1, 3, k + 1);
    Plot(wt.Select(Math.Cos).ToArray(), wt.Select(s => Math.Cos(s - d)).ToArray(), "#2a78d6", 2);
    Frame(1.2);
    Title(names[k]);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Sunlight above the atmosphere: about 1361 W/m². Treated as one wave, the amplitudes, and the pressure $I/c$ on a black surface.

```ndsharp
double I = 1361, E0 = Waves.Amplitude(I);
Console.WriteLine($"E0 = {E0:0} V/m, B0 = {E0 / C0 * 1e6:0.00} uT, pressure {Waves.RadiationPressure(I, false) * 1e6:0.00} uPa");
```

```text
E0 = 1013 V/m, B0 = 3.38 uT, pressure 4.54 uPa
```

## Check

The average of $|\vec S|$ over a period equals (1), and the electric and magnetic energies are equal.

```ndsharp
int n = 1000;
double mean = 0;
for (int i = 0; i < n; i++)
{
    var at = V(2 * Math.PI * i / n, 0);
    mean += FieldEnergy.Poynting(Waves.PlaneE(E0, 1.0, at, 0), Waves.PlaneB(E0, 1.0, at, 0)).X / n;
}
Console.WriteLine($"mean S = {mean:0.0} W/m2");
Console.WriteLine($"u_E = {FieldEnergy.Density(V(0, E0), V(0, 0)) * 1e6:0.000} uJ/m3, u_B = {FieldEnergy.Density(V(0, 0), V(0, 0, E0 / C0)) * 1e6:0.000} uJ/m3");
Check(Math.Abs(mean - I) < 0.01, "intensity");
```

```text
mean S = 1361.0 W/m2
u_E = 4.540 uJ/m3, u_B = 4.540 uJ/m3
```

### Answer

About 1 kV/m and 3.4 µT, with a pressure of a few micropascals: weak in force, large in power. Polarisation is how the direction of $\vec E$ moves in time; the intensity does not see it, a polariser does.

## Limits

Sunlight is not one wave: it is a mixture of frequencies and polarisations with random phases. The numbers are root mean equivalents.

## Exercises

1. How does $E_0$ change if the intensity falls to a quarter?
2. Why is the pressure on a mirror twice as large?

### Solutions

1. It halves.
2. The momentum of the wave is reversed, not just absorbed.

## Summary

- $\vec E\perp\vec B\perp\hat k$, $E=cB$.
- $I=\varepsilon_0cE_0^2/2$.
