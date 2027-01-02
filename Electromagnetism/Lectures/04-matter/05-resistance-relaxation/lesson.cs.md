# 4.5 Resistance and charge relaxation

**Question.** How is resistance related to capacitance, and how fast does charge leave the inside of a conductor?

**You need:** 4.4, 2.8. **You get:** the identity RC = ε/σ.

## The idea

In a steady current $\nabla\cdot\vec J=0$ and $\vec J=\sigma\vec E$: the potential solves Laplace's equation, as in electrostatics. For the same electrodes in a uniform medium therefore

$$RC=\frac{\varepsilon}{\sigma} \tag{1}$$

Inside a conductor, continuity and Gauss give $\partial_t\rho=-\sigma\rho/\varepsilon$: a charge placed there disappears as $e^{-t/\tau}$ with the **relaxation time** $\tau=\varepsilon/\sigma$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.CoaxialResistance`, `Conduction.RelaxationTime(εr, σ)` and `Capacitance.Coaxial`.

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

The insulation of 100 m of coaxial cable, $a=1$ mm, $b=3$ mm, $\varepsilon_r=2.3$, $\sigma=10^{-14}$ S/m.

```ndsharp
double R = Conduction.CoaxialResistance(1e-3, 3e-3, 100.0, 1e-14);
double C = Capacitance.Coaxial(1e-3, 3e-3) * 2.3 * 100;
Console.WriteLine($"R = {R:E2} ohm, C = {C * 1e9:0.00} nF, RC = {R * C:0.0} s, eps / sigma = {Conduction.RelaxationTime(2.3, 1e-14):0.0} s");
Check(Math.Abs(R * C / Conduction.RelaxationTime(2.3, 1e-14) - 1) < 1e-12, "RC = eps / sigma");
```

```text
R = 1.75E+011 ohm, C = 11.65 nF, RC = 2036.5 s, eps / sigma = 2036.5 s
```

## The relaxation times

From a metal to a good insulator: thirty orders of magnitude.

```ndsharp
foreach (var (name, er, sigma) in new[] { ("copper", 1.0, 5.96e7), ("sea water", 80.0, 4.0), ("glass", 6.0, 1e-12), ("fused quartz", 3.8, 1e-17) })
    Console.WriteLine($"{name,-13} tau = {Conduction.RelaxationTime(er, sigma):E1} s");
```

```text
copper        tau = 1.5E-019 s
sea water     tau = 1.8E-010 s
glass         tau = 5.3E+001 s
fused quartz  tau = 3.4E+006 s
```

### Answer

$RC=\varepsilon/\sigma$: measure one and the other is known. In copper the inside is neutral after about $10^{-19}$ s; in good insulators a charge stays for days.

## Limits

The time for copper is shorter than the collision time (4.4), so Ohm's law is not really valid on that scale: the number only says "at once".

## Exercises

1. The resistance of a hemisphere electrode of radius $a$ into ground?
2. Why does (1) not depend on the shape?

### Solutions

1. $1/2\pi\sigma a$.
2. Both come from the same solution of Laplace's equation.

## Summary

- Steady currents obey Laplace like static fields.
- $\tau=\varepsilon/\sigma$ is the time of charge relaxation.
