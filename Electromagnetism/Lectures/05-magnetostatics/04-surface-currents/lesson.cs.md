# 5.4 Where B jumps: currents on surfaces

**Question.** A charged ball spins. What is the field inside it, outside it, and across its skin?

**You need:** 5.3, 5.2. **You get:** the boundary conditions of $B$ and the field of a spinning charged sphere.

## The idea

Gauss's law for $\vec B$ and Ampère's law over a thin box and a thin loop give, across a surface carrying a current $\vec K$ per metre,

$$\vec B_{above}-\vec B_{below}=\mu_0\,\vec K\times\hat n \tag{1}$$

The normal component is continuous; the tangential one jumps. A sphere of surface charge $\sigma$ turning at $\omega$ has $\vec K=\sigma\,\vec\omega\times\vec r$, a uniform field $\tfrac23\mu_0\sigma\omega R$ inside, and outside the field of a dipole $m=\tfrac{4\pi}{3}\sigma\omega R^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`SurfaceCurrents.Jump(K, n)` is (1), `SheetField` the flat sheet, `SpinningSphere(σ, ω, R, p)` the field of the ball.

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

$B_z$ along the radius in the equatorial plane, for a sphere of radius 0.3 m.

```ndsharp
double sigma = 1e-6, omega = 100, R = 0.3;
var x = Linspace(0, 0.9, 400);
NewFigure(8, 4);
Plot(x, x.Select(s => SurfaceCurrents.SpinningSphere(sigma, omega, R, V(s, 0)).Z).ToArray(), "#2a78d6", 2);
XLabel("distance from the axis (m)"); YLabel("B_z (T)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check the jump

```ndsharp
var n = Coordinates.FromSpherical(1.0, 1.1, 0.4);
var K1 = Cross(V(0, 0, sigma * omega), n * R);
var jump = SurfaceCurrents.SpinningSphere(sigma, omega, R, n * (R + 1e-9)) - SurfaceCurrents.SpinningSphere(sigma, omega, R, n * (R - 1e-9));
var expected = SurfaceCurrents.Jump(K1, n);
Console.WriteLine($"jump     {jump.Length:E4} T");
Console.WriteLine($"mu0 |K|  {expected.Length:E4} T");
Console.WriteLine($"normal component of the jump {Dot(jump, n):E1} T");
Check((jump - expected).Length < 1e-6 * expected.Length, "the jump is mu0 K x n");
```

```text
jump     3.3598E-011 T
mu0 |K|  3.3598E-011 T
normal component of the jump -1.1E-019 T
```

## Against the sum of its rings

The ball is 120 current loops, each computed by Biot and Savart.

```ndsharp
var at = V(0.4, 0.1, 0.25);
var sum = V(0, 0);
int rings = 120;
for (int i = 0; i < rings; i++)
{
    double theta = (i + 0.5) * Math.PI / rings, current = sigma * omega * R * R * Math.Sin(theta) * Math.PI / rings;
    sum += Magnetostatics.BiotSavart(Curves.Circle(V(0, 0, R * Math.Cos(theta)), R * Math.Sin(theta)), current)(at);
}
var closed = SurfaceCurrents.SpinningSphere(sigma, omega, R, at);
Console.WriteLine($"rings  B = ({sum.X:E3}, {sum.Y:E3}, {sum.Z:E3}) T");
Console.WriteLine($"dipole B = ({closed.X:E3}, {closed.Y:E3}, {closed.Z:E3}) T");
Check((sum - closed).Length < 2e-3 * closed.Length, "sum of rings");
```

```text
rings  B = (3.905E-012, 9.762E-013, -5.857E-013) T
dipole B = (3.905E-012, 9.763E-013, -5.858E-013) T
```

### Answer

Uniform inside, exactly a dipole outside; on the skin the tangential field jumps by $\mu_0K$.

## Limits

A current sheet of zero thickness is an idealisation: in a real conductor the jump is spread over the skin depth or the thickness of the layer.

## Exercises

1. What is the jump across a flat sheet carrying 5 A/m?
2. Two parallel sheets with opposite currents: where is the field?

### Solutions

1. $\mu_0\cdot5=6.3\ \mu$T.
2. Only between them, $\mu_0K$.

## Summary

- $B_\perp$ is continuous, $B_\parallel$ jumps by $\mu_0K$.
- A spinning charged sphere is a uniform magnet inside and a dipole outside.
