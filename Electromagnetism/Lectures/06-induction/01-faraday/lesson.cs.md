# 6.1 Faraday's law of induction

**Question.** A magnet passes through a coil. What voltage appears, and why?

**You need:** 1.3, 5.2. **You get:** the induced electromotive force as the rate of change of flux.

## The idea

The **electromotive force** round a loop equals minus the rate of change of the magnetic flux through it:

$$\mathcal E = -\frac{d\Phi_B}{dt},\qquad\Phi_B=\int_S\vec B\cdot d\vec A \tag{1}$$

With $N$ turns, $\mathcal E = -N\,d\Phi/dt$. It does not matter **why** the flux changes: the field changes, the loop moves or turns. The minus sign is Lenz's rule: the induced current opposes the change.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.Emf(flux, t, dt, turns)` is (1); `Induction.DipoleFlux` is the flux of the magnet; `Fields.MagneticDipole` its field.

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

A small magnet (dipole moment $m = 1$ A m²) moves along the axis of a loop of radius 5 cm at 1 m/s. On the axis the flux through the loop is $\Phi = \mu_0 m R^2/2(R^2+z^2)^{3/2}$.

```ndsharp
static double Phi(double z) => Induction.DipoleFlux(1.0, 0.05, z);
double speed = 1, dt = 1e-5;
var t = Linspace(-0.25, 0.25, 501);
var emf = t.Select(s => Induction.Emf(u => Phi(speed * u), s, dt)).ToArray();
NewFigure(8, 6);
Subplot(2, 1, 1); Plot(t, t.Select(s => Phi(speed * s) * 1e6).ToArray(), "#2a78d6", 2); Title("flux through the loop (uWb)");
Subplot(2, 1, 2); Plot(t, emf.Select(v => v * 1e3).ToArray(), "#eb6834", 2); Title("emf in one turn (mV)"); XLabel("time (s)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The peak voltage of a 100 turn coil at two speeds, and the sum of the voltage over the whole pass.

```ndsharp
foreach (var v in new[] { 1.0, 2 })
{
    var e = t.Select(s => Induction.Emf(u => Phi(v * u), s, dt, 100)).ToArray();
    Console.WriteLine($"{v} m/s: peak {e.Max() * 1e3:0.0} mV");
}
double integral = emf.Sum() * (t[1] - t[0]);
Console.WriteLine($"integral of the emf over the pass: {Math.Abs(integral) * 1e9:0.0} nV s");
```

```text
1 m/s: peak 21.6 mV
2 m/s: peak 43.1 mV
integral of the emf over the pass: 0.0 nV s
```

## Check

The flux formula against the sum of the dipole field over the disc, at $z = 3$ cm.

```ndsharp
var dipole = Fields.MagneticDipole(V(0, 0, 1), V(0, 0, 0.03));
double flux = VectorCalculus.Flux(dipole, Surfaces.Disc(V(0, 0), 0.05));
Console.WriteLine($"sum over the disc {flux * 1e6:0.000} uWb, formula {Phi(0.03) * 1e6:0.000} uWb");
Check(Math.Abs(flux / Phi(0.03) - 1) < 1e-3, "flux of a dipole");
```

```text
sum over the disc 7.922 uWb, formula 7.923 uWb
```

### Answer

A pulse up and a pulse down: while the magnet approaches the flux grows, while it leaves the flux falls, and the voltage has opposite signs. Twice the speed gives twice the voltage for half the time; the integral over the pass is zero because the flux starts and ends at zero.

## Limits

The magnet is treated as a point dipole, good when it is much smaller than the coil. The current induced in a closed coil also brakes the magnet (6.3), ignored here.

## Exercises

1. A 10 cm² loop in a field that grows by 0.5 T in 10 ms. Voltage?
2. A loop moves in a uniform field without turning. Voltage?

### Solutions

1. $10^{-3}\cdot 0.5/0.01 = 50$ mV.
2. Zero: the flux does not change.

## Summary

- $\mathcal E=-N\,d\Phi/dt$.
- Only the change of flux matters.
