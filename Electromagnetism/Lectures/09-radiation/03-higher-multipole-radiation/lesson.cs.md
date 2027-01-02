# 9.3 Beyond the electric dipole

**Question.** If the dipole moment does not change, can a source still radiate?

**You need:** 9.2, 2.6. **You get:** the power of magnetic dipole and electric quadrupole radiation.

## The idea

The next terms of the expansion of the retarded potentials in (size of source)/(wavelength) are a **magnetic dipole** $m_0\cos\omega t$ and an **electric quadrupole** $Q_{ij}\cos\omega t$, with mean powers

$$\bar P_m=\frac{\mu_0 m_0^2\omega^4}{12\pi c^3}, \qquad \bar P_Q=\frac{\mu_0\,\omega^6}{1440\pi c^3}\sum_{ij}Q_{ij}^2 \tag{1}$$

Both are smaller than the electric dipole's by about $(v/c)^2$, where $v$ is the speed of the charges.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.MagneticDipolePower(m0, ω)` and `QuadrupolePower(Q, ω)` are (1); `RetardedLoopPotential` and `LienardWiechert` give the fields to check them with.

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

## A small loop

Formula (1) against the retarded potential of a loop of 1 cm with 2 A at 1 Grad/s. The pattern goes as $\sin^2\theta$, so the total power is $8\pi/3$ times $r^2S$ at 90°.

```ndsharp
var loop = Curves.Circle(V(0, 0), 0.01);
double w = 1e9, r = 100, period = 2 * Math.PI / w, mean = 0, h = period / 2000;
var at = V(r, 0, 0);
for (int i = 0; i < 16; i++)
{
    double t = r / C0 + i * period / 16;
    var rate = (Radiation.RetardedLoopPotential(loop, 2.0, w, at, t + h) - Radiation.RetardedLoopPotential(loop, 2.0, w, at, t - h)) / (2 * h);
    mean += (rate.Y * rate.Y + rate.Z * rate.Z) / (Mu0 * C0) / 16;
}
double measured = 8 * Math.PI / 3 * mean * r * r, formula = Radiation.MagneticDipolePower(2.0 * Math.PI * 1e-4, w);
Console.WriteLine($"from the potential {measured:E4} W");
Console.WriteLine($"formula            {formula:E4} W");
Check(Math.Abs(measured / formula - 1) < 2e-3, "magnetic dipole");
```

```text
from the potential 4.8823E-004 W
formula            4.8840E-004 W
```

## Two charges in opposition

$+q$ at $\pm d\cos\omega t$ along $z$, with $-2q$ at rest: the dipole moment is always zero, and $Q_{zz}$ oscillates at $2\omega$. The pattern is $\sin^2\theta\cos^2\theta$, so the total is $32\pi/15$ times $r^2S$ at 45°.

```ndsharp
double q = 1e-9, d = 0.01, om = 0.01 * C0 / d, far = 60 * C0 / om, T = Math.PI / om, flux = 0;
var n = V(Math.Sin(Math.PI / 4), 0, Math.Cos(Math.PI / 4));
for (int i = 0; i < 16; i++)
{
    double t = far / C0 + i * T / 16;
    var e = V(0, 0);
    foreach (int side in new[] { 1, -1 })
        e += Radiation.LienardWiechert<double>(q, s => V(0, 0, side * d * Math.Cos(om * s)), s => V(0, 0, -side * d * om * Math.Sin(om * s)),
            s => V(0, 0, -side * d * om * om * Math.Cos(om * s)), n * far, t).E;
    var across = e - n * Dot(e, n);
    flux += Dot(across, across) / (Mu0 * C0) / 16;
}
var Q = new double[3, 3];
(Q[0, 0], Q[1, 1], Q[2, 2]) = (-q * d * d, -q * d * d, 2 * q * d * d);
double seen = 32 * Math.PI / 15 * flux * far * far, predicted = Radiation.QuadrupolePower(Q, 2 * om);
Console.WriteLine($"from the moving charges {seen:E3} W");
Console.WriteLine($"formula                 {predicted:E3} W");
Check(Math.Abs(seen / predicted - 1) < 2e-2, "quadrupole");
```

```text
from the moving charges 2.873E-008 W
formula                 2.874E-008 W
```

### Answer

Yes: through a changing magnetic moment or quadrupole. It is much weaker, and its power grows faster with frequency ($\omega^6$ for the quadrupole).

## Limits

The sources are small compared with the wavelength. A charge or a spherically symmetric pulsation radiates in no order.

## Exercises

1. By how much does the quadrupole power grow if $\omega$ doubles, at fixed size?
2. Two opposite dipoles side by side: which moment is left?

### Solutions

1. $2^6=64$ times.
2. The quadrupole.

## Summary

- Magnetic dipole and electric quadrupole are the next order in $v/c$.
- $\bar P_m\propto\omega^4$, $\bar P_Q\propto\omega^6$.
