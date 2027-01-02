# 3.4 Separation on a sphere: Legendre polynomials

**Question.** The surface of a sphere is held at a potential that depends on the angle. What is the potential inside?

**You need:** 3.3, 1.6. **You get:** Legendre polynomials and a conducting sphere in a field.

## The idea

With symmetry about an axis the separated solutions are $r^lP_l(\cos\theta)$ and $r^{-l-1}P_l(\cos\theta)$. Inside a sphere only the first are finite:

$$V(r,\theta)=\sum_l A_l\left(\frac rR\right)^l P_l(\cos\theta), \qquad A_l=\frac{2l+1}{2}\int_0^\pi V(R,\theta)P_l(\cos\theta)\sin\theta\,d\theta \tag{1}$$

The **Legendre polynomials** are $1, x, (3x^2-1)/2,\dots$ A grounded conducting sphere in a uniform field $E_0$ needs only $l=1$:

$$V=-E_0\left(r-\frac{a^3}{r^2}\right)\cos\theta \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.Legendre(l, x)`, `InsideSphere(surface, R, r, θ, terms)` for (1), `Hemispheres(V0)` for a surface of two halves, `SphereInField` for (2).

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

```ndsharp
var x = Linspace(-1, 1, 201);
NewFigure(8, 4);
string[] colors = ["#2a78d6", "#1b9e5a", "#eb6834", "#8250c4"];
for (int l = 1; l <= 4; l++) Plot(x, x.Select(s => BoundaryValues.Legendre(l, s)).ToArray(), colors[l - 1], 2, label: $"P{l}");
XLabel("cos theta"); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The upper half at $+1$ V, the lower at $-1$ V. Values on the axis.

```ndsharp
var halves = BoundaryValues.Hemispheres(1.0);
foreach (var r in new[] { 0.1, 0.5, 0.9 })
    Console.WriteLine($"r = {r} R: V = {BoundaryValues.InsideSphere(halves, 1.0, r, 0.0, 30):0.0000} V");
double centre = BoundaryValues.InsideSphere(halves, 1.0, 0.0, 0.0, 30);
Check(Math.Abs(centre) < 1e-9, "zero at the centre");
```

```text
r = 0.1 R: V = 0.1491 V
r = 0.5 R: V = 0.6584 V
r = 0.9 R: V = 0.9605 V
```

## The sphere in a field

From (2): the potential is zero on the surface and the radial field there is $3E_0\cos\theta$.

```ndsharp
double a = 0.1, e0 = 1000, h = 1e-7;
foreach (var degrees in new[] { 0, 60, 90 })
{
    double t = degrees * Math.PI / 180;
    double Er = -(BoundaryValues.SphereInField(e0, a, a + h, t) - BoundaryValues.SphereInField(e0, a, a, t)) / h;
    Console.WriteLine($"theta {degrees,2}: E_r / E0 = {Er / e0:0.000}");
    Check(Math.Abs(Er / e0 - 3 * Math.Cos(t)) < 1e-4, "3 cos theta");
}
```

```text
theta  0: E_r / E0 = 3.000
theta 60: E_r / E0 = 1.500
theta 90: E_r / E0 = 0.000
```

### Answer

A series of Legendre polynomials, with coefficients taken from the surface values. A metal sphere in a uniform field becomes a dipole and triples the field at its poles.

## Limits

Without symmetry about an axis one needs spherical harmonics. A jump on the surface makes the series converge slowly near $r=R$.

## Exercises

1. Why do only odd $l$ appear for the two halves?
2. What is the induced dipole moment in (2)?

### Solutions

1. The data is odd under $\theta\to\pi-\theta$.
2. $4\pi\varepsilon_0a^3E_0$.

## Summary

- Inside a sphere: $\sum A_l(r/R)^lP_l(\cos\theta)$.
- A conducting sphere in a field gets a field $3E_0$ at the poles.
