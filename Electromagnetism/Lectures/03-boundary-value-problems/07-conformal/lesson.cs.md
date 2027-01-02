# 3.7 Conjugate functions: the edge of a capacitor

**Question.** What does the field look like at the edge of two parallel plates, where the simple formula fails?

**You need:** 2.8, complex numbers. **You get:** a two-dimensional solution by a conformal map.

## The idea

The real and imaginary parts of an analytic function both satisfy Laplace's equation in two dimensions, and their level curves cross at right angles: one family can be equipotentials, the other field lines. The map

$$z=\frac{d}{2\pi}\left(1+w+e^w\right), \qquad w=u+iv,\quad -\pi\le v\le\pi \tag{1}$$

sends the strip $-\pi\le v\le\pi$ onto the whole plane cut along two half lines: the plates, at distance $d$. There $V=V_0\,v/2\pi$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.PlateEdge(u, v, gap)` returns the point $(x,y)$ of (1) for the coordinates $(u,v)$.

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

Lines of constant $v$ are equipotentials, lines of constant $u$ are field lines.

```ndsharp
NewFigure(8, 6);
var u = Linspace(-5, 3, 161);
foreach (var v in new[] { -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0 })
{
    var line = u.Select(s => BoundaryValues.PlateEdge(s, v * Math.PI, 1.0)).ToArray();
    Plot(line.Select(p => p.X).ToArray(), line.Select(p => p.Y).ToArray(), Math.Abs(v) == 1 ? "#eb6834" : "#2a78d6", Math.Abs(v) == 1 ? 3 : 1.2);
}
var across = Linspace(-Math.PI, Math.PI, 121);
foreach (var s in new[] { -3.0, -2, -1, 0, 1, 2 })
{
    var line = across.Select(v => BoundaryValues.PlateEdge(s, v, 1.0)).ToArray();
    Plot(line.Select(p => p.X).ToArray(), line.Select(p => p.Y).ToArray(), "#8c8c8c", 1);
}
XLim(-1, 1.5); YLim(-1.2, 1.2); AxisEqual();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

Deep between the plates ($u\to-\infty$) the equipotentials are flat and evenly spaced: $y=(v/2\pi)d$.

```ndsharp
foreach (var v in new[] { 0.5, 1.5, 3.0 })
{
    var p = BoundaryValues.PlateEdge(-20.0, v, 1.0);
    Console.WriteLine($"v = {v}: y = {p.Y:0.000000}, v d / 2 pi = {v / (2 * Math.PI):0.000000}");
    Check(Math.Abs(p.Y - v / (2 * Math.PI)) < 1e-6, "uniform field inside");
}
Console.WriteLine($"end of the plate: x = {BoundaryValues.PlateEdge(0.0, Math.PI, 1.0).X:0.000}");
```

```text
v = 0.5: y = 0.079577, v d / 2 pi = 0.079577
v = 1.5: y = 0.238732, v d / 2 pi = 0.238732
v = 3: y = 0.477465, v d / 2 pi = 0.477465
end of the plate: x = 0.000
```

### Answer

The field bulges out beyond the plates and is very strong at the edge. The exact map adds a fringing capacitance to $\varepsilon_0A/d$.

## Limits

Only for two dimensions and infinitely thin plates, for which the field at the edge is infinite. Real designs round the edges or add guard rings.

## Exercises

1. Which map gives the field of a line charge?
2. Why do equipotentials and field lines cross at right angles?

### Solutions

1. The logarithm.
2. A conformal map keeps angles, and in the $w$ plane they are the lines $u$ and $v$.

## Summary

- An analytic function solves two-dimensional electrostatics.
- The map $1+w+e^w$ gives the edge of a plate capacitor.
