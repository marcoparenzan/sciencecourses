# 6.5 Eddy currents: the falling magnet

**Question.** A magnet dropped down a copper pipe falls very slowly, although copper is not magnetic. Why?

**You need:** 6.1, 5.7. **You get:** Lenz's law at work and the terminal speed.

## The idea

The moving magnet changes the flux through every ring of the pipe. The induced currents oppose the change (**Lenz**): they push the magnet back. The drag grows with the speed, so the magnet soon reaches a constant speed at which all the lost height becomes heat. For a dipole in a thin tube of radius $a$, thickness $w$:

$$v=\frac{1024\,Mg\,a^4}{45\,\mu_0^2m^2\sigma w} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.FallingMagnetSpeed(mass, g, m, a, w, σ)` is (1); `Induction.DipoleFlux` is the flux through one ring.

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

## Compute

A 10 g magnet of moment 1 A m² in a copper tube of radius 8 mm and wall 1 mm.

```ndsharp
double mass = 0.01, g = 9.81, m = 1.0, a = 8e-3, w = 1e-3, sigma = 5.96e7;
double v = Induction.FallingMagnetSpeed(mass, g, m, a, w, sigma);
Console.WriteLine($"terminal speed {v * 100:0.0} cm/s; one metre takes {1 / v:0.0} s instead of {Math.Sqrt(2 / g):0.00} s");
```

```text
terminal speed 9.7 cm/s; one metre takes 10.3 s instead of 0.45 s
```

## Check

Add the Joule heat of all the rings. The emf in a ring at height $z$ is $v\,d\Phi/dz$, its resistance $2\pi a/\sigma w\,dz$. The total power must equal $Mgv$.

```ndsharp
double power = 0, h = 1e-5;
for (double z = -0.2 + h / 2; z < 0.2; z += h)
{
    double emf = Induction.Emf(s => Induction.DipoleFlux(m, a, z + v * s), 0.0, 1e-6);
    power += emf * emf / (2 * Math.PI * a / (sigma * w * h));
}
Console.WriteLine($"heat {power * 1000:0.000} mW, gravity {mass * g * v * 1000:0.000} mW");
Check(Math.Abs(power / (mass * g * v) - 1) < 1e-3, "energy balance");
```

```text
heat 9.531 mW, gravity 9.531 mW
```

### Answer

The changing flux drives currents in the pipe whose field brakes the magnet. No contact and no magnetism of the copper are needed, only its conductivity.

## Limits

A point dipole, a thin wall, a slow fall (the currents' own inductance is neglected). The same currents waste energy in transformer cores, which are therefore laminated.

## Exercises

1. What if the tube is slit along its length?
2. How does $v$ depend on $\sigma$?

### Solutions

1. The rings are broken: almost no braking.
2. As $1/\sigma$.

## Summary

- Induced currents oppose their cause.
- At terminal speed gravity's power is Joule heat.
