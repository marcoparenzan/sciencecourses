# 2.5 Potential and equipotentials

**Question.** The electrostatic field has no circulation. What follows?

**You need:** 1.2, 2.2. **You get:** the potential, its level lines and the link with voltage.

## The idea

For charges at rest $\oint\vec E\cdot d\vec l = 0$, so there is a scalar **potential** $V$ with

$$\vec E = -\nabla V,\qquad V_a - V_b = \int_a^b \vec E\cdot d\vec l \tag{1}$$

For a point charge $V = Kq/r$, and potentials of several charges add as numbers. The difference $V_a - V_b$ is the **voltage** of circuit theory. Level lines of $V$ (equipotentials) cross the field lines at right angles.

## The tools of the course

The first cell holds the few functions every lesson uses: vectors, sums along paths and over surfaces, and drawing.

```ndsharp
// Vectors with three components, written once for any IEEE floating point type.
readonly record struct V3<T>(T X, T Y, T Z) where T : IFloatingPointIeee754<T>
{
    public static V3<T> operator +(V3<T> a, V3<T> b) => new(a.X + b.X, a.Y + b.Y, a.Z + b.Z);
    public static V3<T> operator -(V3<T> a, V3<T> b) => new(a.X - b.X, a.Y - b.Y, a.Z - b.Z);
    public static V3<T> operator *(T s, V3<T> a) => new(s * a.X, s * a.Y, s * a.Z);
    public static T Dot(V3<T> a, V3<T> b) => a.X * b.X + a.Y * b.Y + a.Z * b.Z;
    public static V3<T> Cross(V3<T> a, V3<T> b) => new(a.Y * b.Z - a.Z * b.Y, a.Z * b.X - a.X * b.Z, a.X * b.Y - a.Y * b.X);
    public T Norm => T.Sqrt(Dot(this, this));
}

const double Eps0 = 8.8541878128e-12, Mu0 = 1.25663706212e-6, C0 = 299792458.0;
static readonly double K = 1 / (4 * Math.PI * Eps0);

static V3<double> V(double x, double y, double z = 0) => new(x, y, z);
static double Dot(V3<double> a, V3<double> b) => V3<double>.Dot(a, b);
static V3<double> Cross(V3<double> a, V3<double> b) => V3<double>.Cross(a, b);

// Sum of F . dl along the path r(t), a <= t <= b (midpoint rule).
static double LineIntegral(Func<V3<double>, V3<double>> F, Func<double, V3<double>> r, double a, double b, int n = 2000)
{
    double h = (b - a) / n, sum = 0;
    for (int i = 0; i < n; i++) sum += Dot(F(r(a + (i + 0.5) * h)), r(a + (i + 1) * h) - r(a + i * h));
    return sum;
}

// Sum of F . n dA over the surface s(u, v); the normal is (ds/du) x (ds/dv).
static double Flux(Func<V3<double>, V3<double>> F, Func<double, double, V3<double>> s, double u0, double u1, double v0, double v1, int n = 100)
{
    double du = (u1 - u0) / n, dv = (v1 - v0) / n, sum = 0;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
        {
            double u = u0 + (i + 0.5) * du, v = v0 + (j + 0.5) * dv;
            var normal = Cross(s(u + du / 2, v) - s(u - du / 2, v), s(u, v + dv / 2) - s(u, v - dv / 2));
            sum += Dot(F(s(u, v)), normal);
        }
    return sum;
}

// A sphere: u is the angle from the top, v the angle around; the normal points out.
static Func<double, double, V3<double>> Sphere(V3<double> c, double radius) => (u, v) =>
    c + V(radius * Math.Sin(u) * Math.Cos(v), radius * Math.Sin(u) * Math.Sin(v), radius * Math.Cos(u));

static double SphereFlux(Func<V3<double>, V3<double>> F, V3<double> c, double radius) => Flux(F, Sphere(c, radius), 0, Math.PI, 0, 2 * Math.PI);

// A circle in the plane z = z0, anticlockwise seen from above.
static Func<double, V3<double>> Ring(double x0, double y0, double radius, double z0 = 0) => t => V(x0 + radius * Math.Cos(t), y0 + radius * Math.Sin(t), z0);

static double Divergence(Func<V3<double>, V3<double>> F, V3<double> p, double h = 1e-5) =>
    (F(p + V(h, 0)).X - F(p - V(h, 0)).X + F(p + V(0, h)).Y - F(p - V(0, h)).Y + F(p + V(0, 0, h)).Z - F(p - V(0, 0, h)).Z) / (2 * h);

static V3<double> Curl(Func<V3<double>, V3<double>> F, V3<double> p, double h = 1e-5)
{
    V3<double> dx = F(p + V(h, 0)) - F(p - V(h, 0)), dy = F(p + V(0, h)) - F(p - V(0, h)), dz = F(p + V(0, 0, h)) - F(p - V(0, 0, h));
    return (1 / (2 * h)) * V(dy.Z - dz.Y, dz.X - dx.Z, dx.Y - dy.X);
}

// The field of a point charge q (coulomb) placed at "at".
static Func<V3<double>, V3<double>> Charge(double q, V3<double> at) => p => { var d = p - at; double r = d.Norm; return (K * q / (r * r * r)) * d; };

// The magnetic field of a current along the path r(t): the sum of the Biot-Savart pieces.
static Func<V3<double>, V3<double>> Biot(Func<double, V3<double>> r, double a, double b, double current, int n = 120)
{
    double h = (b - a) / n;
    var mid = Enumerable.Range(0, n).Select(i => r(a + (i + 0.5) * h)).ToArray();
    var dl = Enumerable.Range(0, n).Select(i => r(a + (i + 1) * h) - r(a + i * h)).ToArray();
    return p =>
    {
        var sum = V(0, 0);
        for (int i = 0; i < n; i++)
        {
            var d = p - mid[i];
            double size = d.Norm;
            sum += (Mu0 * current / (4 * Math.PI * size * size * size)) * Cross(dl[i], d);
        }
        return sum;
    };
}

// Arrows of the same length on a grid of the plane z = 0: the direction of the field.
void Arrows(Func<V3<double>, V3<double>> F, double half, int count = 13, string color = "#8c8c8c")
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

// A field line in the plane z = 0: small steps along the direction of the field (midpoint method).
void FieldLine(Func<V3<double>, V3<double>> F, double x, double y, double half, string color = "#2a78d6", double sense = 1)
{
    double h = sense * half / 150;
    var xs = new List<double> { x };
    var ys = new List<double> { y };
    for (int i = 0; i < 900; i++)
    {
        var f = F(V(x, y));
        double size = Math.Sqrt(f.X * f.X + f.Y * f.Y);
        if (!(size > 0)) break;
        var g = F(V(x + h / 2 * f.X / size, y + h / 2 * f.Y / size));
        double next = Math.Sqrt(g.X * g.X + g.Y * g.Y);
        if (!(next > 0)) break;
        x += h * g.X / next;
        y += h * g.Y / next;
        if (Math.Abs(x) > half || Math.Abs(y) > half) break;
        xs.Add(x);
        ys.Add(y);
    }
    Plot(xs.ToArray(), ys.ToArray(), color, 1.2);
}

void Dot2(double x, double y, string color = "#eb6834") => Polygon(
    Linspace(0, 2 * Math.PI, 25).Select(t => x + 0.07 * Math.Cos(t)).ToArray(),
    Linspace(0, 2 * Math.PI, 25).Select(t => y + 0.07 * Math.Sin(t)).ToArray(), color, 1);

void Frame(double half) { XLim(-half, half); YLim(-half, half); AxisEqual(); }
```

## The picture

The equipotentials of the dipole of 2.2, with its field lines.

```ndsharp
var plus = Charge(1e-9, V(-0.5, 0));
var minus = Charge(-1e-9, V(0.5, 0));
V3<double> E(V3<double> p) => plus(p) + minus(p);
double Potential(V3<double> p) => K * 1e-9 / (p - V(-0.5, 0)).Norm - K * 1e-9 / (p - V(0.5, 0)).Norm;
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
V3<double> Direct(double t) => a + t * (b - a);
V3<double> Detour(double t) => a + t * (b - a) + V(0, Math.Sin(Math.PI * t));
Console.WriteLine($"V(a) - V(b)  = {Potential(a) - Potential(b):0.0000} V");
Console.WriteLine($"direct path  = {LineIntegral(E, Direct, 0, 1):0.0000} V");
Console.WriteLine($"curved path  = {LineIntegral(E, Detour, 0, 1):0.0000} V");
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
double h = 1e-5;
var gradient = V((Potential(p + V(h, 0)) - Potential(p - V(h, 0))) / (2 * h), (Potential(p + V(0, h)) - Potential(p - V(0, h))) / (2 * h));
Console.WriteLine($"E       = ({E(p).X:0.000}, {E(p).Y:0.000})");
Console.WriteLine($"-grad V = ({-gradient.X:0.000}, {-gradient.Y:0.000})");
Check((E(p) + gradient).Norm < 1e-5, "E = -grad V");
```

```text
E       = (12.589, -7.758)
-grad V = (12.589, -7.758)
```

### Answer

No circulation means the work between two points does not depend on the path, so one number per point, the potential, holds the whole field. Its differences are voltages; Kirchhoff's voltage law is the statement that the circulation is zero.

## Limits

With a changing magnetic field the circulation of $\vec E$ is **not** zero (3.3): then "the voltage between two points" depends on the path.

## Exercises

1. Potential on the plane half way between the two charges of a dipole?
2. Why do field lines cross equipotentials at right angles?

### Solutions

1. Zero.
2. Moving along a level line does not change $V$, so $\vec E$ has no component along it.

## Summary

- $\vec E = -\nabla V$ for static charges.
- Voltage is a difference of potential.
