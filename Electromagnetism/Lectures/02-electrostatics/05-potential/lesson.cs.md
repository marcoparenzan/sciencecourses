# 2.5 Potential and equipotentials

**Question.** The electrostatic field has no circulation. What follows?

**You need:** 1.2, 2.2. **You get:** the potential, its level lines and the link with voltage.

## The idea

For charges at rest $\oint\vec E\cdot d\vec l = 0$, so there is a scalar **potential** $V$ with

$$\vec E = -\nabla V,\qquad V_a - V_b = \int_a^b \vec E\cdot d\vec l \tag{1}$$

For a point charge $V = Kq/r$, and potentials of several charges add as numbers. The difference $V_a - V_b$ is the **voltage** of circuit theory. Level lines of $V$ (equipotentials) cross the field lines at right angles.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Potential(charges, p)` is the potential; `Fields.PotentialOf` gives it as a function; `VectorCalculus.Gradient` checks (1).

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

The equipotentials of the dipole of 2.2, with its field lines.

```ndsharp
PointCharge<double>[] pair = [new(1e-9, V(-0.5, 0)), new(-1e-9, V(0.5, 0))];
var E = Electrostatics.FieldOf(pair);
var Potential = Fields.PotentialOf<double>(pair);
var grid = Linspace(-2, 2, 100);
var z = grid.Select(y => grid.Select(x => Potential(V(x, y))).ToArray()).ToArray();
NewFigure(6, 6);
Contour(grid, grid, z, [-16, -8, -4, -2, 2, 4, 8, 16], "#eb6834");
for (int k = 0; k < 8; k++) FieldLine(E, -0.5 + 0.1 * Math.Cos((k + 0.5) * Math.PI / 4), 0.1 * Math.Sin((k + 0.5) * Math.PI / 4), 2);
Frame(2);
Title("equipotentials (orange) and field lines (blue)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The voltage between two points, from $V$ and from two different paths of $\vec E$.

```ndsharp
var a = V(-1, 0.5);
var b = V(1, 1);
var detour = new Curve<double>(t => a + t * (b - a) + V(0, Math.Sin(Math.PI * t)), 0, 1);
Console.WriteLine($"V(a) - V(b)  = {Potential(a) - Potential(b):0.0000} V");
Console.WriteLine($"direct path  = {VectorCalculus.LineIntegral(E, Curves.Segment(a, b)):0.0000} V");
Console.WriteLine($"curved path  = {VectorCalculus.LineIntegral(E, detour):0.0000} V");
```

```text
V(a) - V(b)  = 10.0794 V
direct path  = 10.0794 V
curved path  = 10.0794 V
```

## Check

The field is minus the slope of the potential.

```ndsharp
var p = V(0.2, 0.7);
var gradient = VectorCalculus.Gradient(Potential, p);
Console.WriteLine($"E       = ({E(p).X:0.000}, {E(p).Y:0.000})");
Console.WriteLine($"-grad V = ({-gradient.X:0.000}, {-gradient.Y:0.000})");
Check((E(p) + gradient).Length < 1e-5, "E = -grad V");
```

```text
E       = (12.589, -7.758)
-grad V = (12.589, -7.758)
```

### Answer

No circulation means the work between two points does not depend on the path, so one number per point, the potential, holds the whole field. Its differences are voltages; Kirchhoff's voltage law is the statement that the circulation is zero.

## Limits

With a changing magnetic field the circulation of $\vec E$ is **not** zero (6.2): then "the voltage between two points" depends on the path.

## Exercises

1. Potential on the plane half way between the two charges of a dipole?
2. Why do field lines cross equipotentials at right angles?

### Solutions

1. Zero.
2. Moving along a level line does not change $V$, so $\vec E$ has no component along it.

## Summary

- $\vec E = -\nabla V$ for static charges.
- Voltage is a difference of potential.
