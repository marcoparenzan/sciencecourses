# 2.4 Gauss at work: sphere, line, plane

**Question.** When does Gauss's law give the field directly, without adding over the charges?

**You need:** 2.3. **You get:** the fields of three symmetric charges, checked by direct sums.

## The idea

With enough symmetry, choose a surface on which $E$ is constant:

| Charge | Surface | Field |
|---|---|---|
| Ball of charge $Q$, radius $R$ | sphere | $KQr/R^3$ inside, $KQ/r^2$ outside |
| Line, $\lambda$ C/m | cylinder | $\lambda/2\pi\varepsilon_0 r$ |
| Plane, $\sigma$ C/m² | flat box | $\sigma/2\varepsilon_0$ |

One, two, three directions of symmetry: the field falls as $1/r^2$, $1/r$, or not at all.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.BallField`, `LineField`, `PlaneField` are the table; `SegmentField` and `DiscField` are the finite line and disc.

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

The three laws, all equal to 1 at $r=1$.

```ndsharp
var r = Linspace(0.05, 3, 120);
NewFigure(8, 4.5);
Plot(r, r.Select(x => Electrostatics.BallField(1 / K, 1.0, x)).ToArray(), "#2a78d6", 2, label: "ball");
Plot(r, r.Select(x => Electrostatics.LineField(2 * Math.PI * Eps0, x)).ToArray(), "#eb6834", 2, label: "line");
Plot(r, r.Select(x => Electrostatics.PlaneField(2 * Eps0)).ToArray(), "#1b9e5a", 2, label: "plane");
XLabel("distance"); YLim(0, 4); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A **line** of length $2L$, $\lambda = 1$ nC/m, at $r=0.5$ m: add the pieces and let $L$ grow.

```ndsharp
double lambda = 1e-9, at = 0.5;
foreach (var half in new[] { 0.5, 5.0, 50 }) Console.WriteLine($"L = {half,3} m: E = {Electrostatics.SegmentField(lambda, half, at):0.000} V/m");
Console.WriteLine($"Gauss, infinite line: {Electrostatics.LineField(lambda, at):0.000} V/m");
```

```text
L = 0.5 m: E = 25.421 V/m
L =   5 m: E = 35.772 V/m
L =  50 m: E = 35.948 V/m
Gauss, infinite line: 35.950 V/m
```

## Check

A **disc** of radius $R$, $\sigma = 1$ nC/m², at 0.1 m from its centre: add the rings.

```ndsharp
double sigma = 1e-9, z0 = 0.1;
foreach (var radius in new[] { 0.1, 1.0, 10 }) Console.WriteLine($"R = {radius,3} m: E = {Electrostatics.DiscField(sigma, radius, z0):0.000} V/m");
Console.WriteLine($"Gauss, infinite plane: {Electrostatics.PlaneField(sigma):0.000} V/m");
Check(Math.Abs(Electrostatics.DiscField(sigma, 10, z0) / Electrostatics.PlaneField(sigma) - 1) < 0.02, "a wide disc is a plane");
```

```text
R = 0.1 m: E = 16.540 V/m
R =   1 m: E = 50.851 V/m
R =  10 m: E = 55.906 V/m
Gauss, infinite plane: 56.470 V/m
```

### Answer

For a ball, a long line and a wide plane, symmetry says where the field points and where it is constant, so the flux is just field times area. The direct sums approach the same values as the line and the disc grow.

## Limits

Infinite lines and planes do not exist. The formulas hold near the middle, at distances small compared with the size.

## Exercises

1. Field between two parallel planes with $+\sigma$ and $-\sigma$?
2. Field inside a hollow charged sphere?

### Solutions

1. $\sigma/\varepsilon_0$ between them, zero outside: the parallel plate capacitor.
2. Zero: no charge inside the Gaussian sphere.

## Summary

- Sphere $1/r^2$, line $1/r$, plane constant.
- Gauss gives the field only with symmetry.
