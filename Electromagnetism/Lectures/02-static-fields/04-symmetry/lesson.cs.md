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

The three laws, all equal to 1 at $r=1$.

```ndsharp
var r = Linspace(0.05, 3, 120);
NewFigure(8, 4.5);
Plot(r, r.Select(x => x < 1 ? x : 1 / (x * x)).ToArray(), "#2a78d6", 2, label: "ball");
Plot(r, r.Select(x => 1 / x).ToArray(), "#eb6834", 2, label: "line");
Plot(r, r.Select(x => 1.0).ToArray(), "#1b9e5a", 2, label: "plane");
XLabel("distance"); YLim(0, 4); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A **line** of length $2L$, $\lambda = 1$ nC/m, at $r=0.5$ m: add the pieces and let $L$ grow.

```ndsharp
double lambda = 1e-9, at = 0.5;
double Line(double half, int n = 100000)
{
    double h = 2 * half / n, sum = 0;
    for (int i = 0; i < n; i++) { double z = -half + (i + 0.5) * h; sum += K * lambda * h * at / Math.Pow(at * at + z * z, 1.5); }
    return sum;
}
foreach (var half in new[] { 0.5, 5.0, 50 }) Console.WriteLine($"L = {half,3} m: E = {Line(half):0.000} V/m");
Console.WriteLine($"Gauss, infinite line: {lambda / (2 * Math.PI * Eps0 * at):0.000} V/m");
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
double Disc(double radius, int n = 100000)
{
    double h = radius / n, sum = 0;
    for (int i = 0; i < n; i++) { double s = (i + 0.5) * h; sum += K * sigma * 2 * Math.PI * s * h * z0 / Math.Pow(s * s + z0 * z0, 1.5); }
    return sum;
}
foreach (var radius in new[] { 0.1, 1.0, 10 }) Console.WriteLine($"R = {radius,3} m: E = {Disc(radius):0.000} V/m");
Console.WriteLine($"Gauss, infinite plane: {sigma / (2 * Eps0):0.000} V/m");
Check(Math.Abs(Disc(10) / (sigma / (2 * Eps0)) - 1) < 0.02, "a wide disc is a plane");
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
