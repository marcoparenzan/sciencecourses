# 1.1 A field: a value at every point

**Question.** The laws of electromagnetism speak of E and B. What kind of object are they, and how can one be drawn?

**You need:** vectors, functions of several variables. **You get:** two ways to draw a field.

## The idea

A **field** assigns a value to every point of space. Temperature is a scalar field; the wind is a **vector field**. Electromagnetism has two vector fields:

- $\vec E(\vec r, t)$, the **electric field**: the force on a unit charge at rest;
- $\vec B(\vec r, t)$, the **magnetic field**: what bends the path of a moving charge.

The whole theory says how charges and currents make these fields (Maxwell's equations, parts 2 to 7) and how the fields push charges (the Lorentz force, 7.4).

A field is drawn with **arrows** (the direction at the points of a grid) or with **field lines** (curves that follow the field at every point):

$$\frac{d\vec r}{ds} = \frac{\vec F(\vec r)}{|\vec F(\vec r)|} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Vector3<T>` (from `MathemaSharp.Geometry`) is the vector; `Fields.Linear(r1, r2, r3)` is the field $\vec F = M\vec r$; `FieldLines.Trace` integrates equation (1).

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

A made-up plane field with a swirl and an outflow, $\vec F = (x - y,\; x + y)$.

```ndsharp
var F = Fields.Linear(V(1, -1), V(1, 1), V(0, 0));
NewFigure(6, 6);
Arrows(F, 2);
for (int k = 0; k < 6; k++) FieldLine(F, 0.15 * Math.Cos(k * Math.PI / 3), 0.15 * Math.Sin(k * Math.PI / 3), 2);
Frame(2);
Title("arrows and six field lines");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The arrows of the picture all have the same length: the **strength** is lost. It is a separate number at each point.

```ndsharp
foreach (var p in new[] { V(0, 0), V(1, 0), V(1, 1), V(2, 2) })
{
    var f = F(p);
    Console.WriteLine($"at ({p.X}, {p.Y}): F = ({f.X}, {f.Y}), strength {f.Length:0.000}");
}
```

```text
at (0, 0): F = (0, 0), strength 0.000
at (1, 0): F = (1, 1), strength 1.414
at (1, 1): F = (0, 2), strength 2.000
at (2, 2): F = (0, 4), strength 4.000
```

## Check

The same vector type works with binary and decimal numbers: it is written once, with **generic math**. The length of $(1,1)$ is $\sqrt2$.

```ndsharp
static void Length<T>() where T : IFloatingPointIeee754<T>
{
    var v = new Vector3<T>(T.One, T.One, T.Zero);
    Console.WriteLine($"{typeof(T).Name,-9} {v.Length}");
}
Length<float>(); Length<double>(); Length<Decimal32>(); Length<Decimal64>(); Length<Decimal128>();
Check(Math.Abs(V(1, 1).Length - Math.Sqrt(2)) < 1e-15, "length of (1, 1)");
```

```text
Single    1.4142135
Double    1.4142135623730951
Decimal32 1.414214
Decimal64 1.414213562373095
Decimal128 1.414213562373095048801688724209698
```

### Answer

$\vec E$ and $\vec B$ are vector fields: three numbers at every point and instant. Arrows show the direction on a grid, field lines show how the directions join up. Neither shows everything: in this picture the strength grows with the distance from the centre, and only the table says so.

## Limits

A field line picture depends on where the lines are started. Dense lines mean a strong field only when the lines are chosen with that rule, as for point charges in three dimensions (2.2). The plane drawings of this course are **slices** of a field in space.

## Exercises

1. Where is $\vec F = (x - y, x + y)$ zero?
2. What are the field lines of $\vec F = (x, y)$?

### Solutions

1. $x = y$ and $x = -y$ together: only at the origin.
2. The half lines leaving the origin.

## Summary

- A field is a function of position; $\vec E$ and $\vec B$ are vector fields.
- Arrows give the direction at points, field lines follow it.
- In C# the vector is `V3<T>`, for any IEEE type.
