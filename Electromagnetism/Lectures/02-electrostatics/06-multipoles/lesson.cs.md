# 2.6 The multipole expansion

**Question.** Far from a group of charges, how much of their arrangement can still be seen?

**You need:** 2.5. **You get:** monopole, dipole and quadrupole.

## The idea

For $r$ much larger than the size of the group, the potential is a series in $1/r$:

$$V = \frac{1}{4\pi\varepsilon_0}\left[\frac{Q}{r} + \frac{\vec p\cdot\vec r}{r^3} + \frac12\sum_{ij}\frac{Q_{ij}x_ix_j}{r^5} + \dots\right] \tag{1}$$

with the total charge $Q=\sum q$, the **dipole moment** $\vec p=\sum q\vec r$ and the **quadrupole tensor** $Q_{ij}=\sum q\,(3x_ix_j-r^2\delta_{ij})$. The first term that is not zero dominates far away.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.DipoleMoment`, `Quadrupole` and `MultipolePotential(charges, p, order)` are the terms of (1); `Potential` is the exact sum; `DipoleForce` is the push between two dipoles.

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

Three charges with total charge 1 nC, at 1, 3 and 10 m.

```ndsharp
PointCharge<double>[] group = [new(1e-9, V(0.1, 0)), new(-1e-9, V(-0.1, 0.1)), new(1e-9, V(0, -0.2))];
var moment = Electrostatics.DipoleMoment<double>(group);
Console.WriteLine($"Q = {group.Sum(c => c.Q) * 1e9} nC, p = ({moment.X * 1e9:0.00}, {moment.Y * 1e9:0.00}) nC m");
foreach (var d in new[] { 1.0, 3, 10 })
{
    var p = V(0.6 * d, 0.8 * d);
    double exact = Electrostatics.Potential<double>(group, p);
    var errors = Enumerable.Range(0, 3).Select(k => Math.Abs(Electrostatics.MultipolePotential<double>(group, p, k) / exact - 1)).ToArray();
    Console.WriteLine($"r = {d,2} m: relative error monopole {errors[0]:E1}, dipole {errors[1]:E1}, quadrupole {errors[2]:E1}");
    Check(errors[2] < errors[1] && errors[1] < errors[0], "each term helps");
}
```

```text
Q = 1 nC, p = (0.20, -0.30) nC m
r =  1 m: relative error monopole 1.0E-001, dipole 3.0E-002, quadrupole 9.5E-004
r =  3 m: relative error monopole 3.8E-002, dipole 3.2E-003, quadrupole 2.3E-005
r = 10 m: relative error monopole 1.2E-002, dipole 2.8E-004, quadrupole 4.8E-007
```

## The quadrupole

Four charges with no total charge and no dipole moment: the potential falls as $1/r^3$.

```ndsharp
PointCharge<double>[] square = [new(1e-9, V(0.1, 0.1)), new(-1e-9, V(-0.1, 0.1)), new(1e-9, V(-0.1, -0.1)), new(-1e-9, V(0.1, -0.1))];
double near = Electrostatics.Potential<double>(square, V(3, 2)), far = Electrostatics.Potential<double>(square, V(30, 20));
Console.WriteLine($"V falls by {near / far:0.0} when r grows by 10");
Check(Math.Abs(near / far - 1000) < 10, "inverse cube");
```

```text
V falls by 1000.6 when r grows by 10
```

## Two dipoles

The dipole is the object left when $Q=0$. Its energy in a field is $-\vec p\cdot\vec E$, so two dipoles push each other with a force that falls as $1/r^4$.

```ndsharp
var pa = V(1e-9, 0); var pb = V(2e-9, 1e-9); var d = V(0.5, 0.3);
var push = Electrostatics.DipoleForce(pa, pb, d);
var slope = VectorCalculus.Gradient(x => Dot(pb, Electrostatics.DipoleField(pa, x)), d, 1e-5);
Console.WriteLine($"force ({push.X * 1e6:0.0000}, {push.Y * 1e6:0.0000}) uN, gradient of p.E ({slope.X * 1e6:0.0000}, {slope.Y * 1e6:0.0000}) uN");
Check((push - slope).Length < 1e-6 * push.Length, "force between dipoles");
```

```text
force (-0.5918, -0.7071) uN, gradient of p.E (-0.5918, -0.7071) uN
```

### Answer

Only the lowest non-zero moment: first the total charge, then the dipole, then the quadrupole. Each further detail is suppressed by one more power of size over distance.

## Limits

The series converges only outside the sphere that contains all the charges. When $Q\ne0$ the dipole moment depends on the choice of origin.

## Exercises

1. Which is the first non-zero moment of a water molecule?
2. Show that $\vec p$ does not depend on the origin when $Q=0$.

### Solutions

1. The dipole: neutral, with the charges not centred.
2. Moving the origin by $\vec a$ changes $\vec p$ by $-Q\vec a=0$.

## Summary

- Far away a group of charges looks like $Q$, then $\vec p$, then $Q_{ij}$.
- Their potentials fall as $1/r$, $1/r^2$, $1/r^3$.
