# 3.1 Charge is conserved: the continuity equation

**Question.** Charge is neither created nor destroyed. How is that written for each point of space?

**You need:** 1.4. **You get:** the continuity equation and Kirchhoff's current law as its special case.

## The idea

$\rho$ is the charge per unit volume, $\vec J$ the current per unit area. The charge inside a volume changes only by what flows through its surface:

$$\frac{d}{dt}\int_V\rho\,dV = -\oint_{\partial V}\vec J\cdot d\vec A\qquad\Longleftrightarrow\qquad\frac{\partial\rho}{\partial t}+\nabla\cdot\vec J=0 \tag{1}$$

This is **local** conservation: charge cannot vanish here and appear far away, it must travel. At a node of a circuit, where no charge piles up, (1) says that the currents sum to zero: Kirchhoff's current law.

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

A made-up cloud of charge on a line, moving to the right at 1 m/s and spreading: $\rho$ at three times.

```ndsharp
static double Rho(double x, double t) { double w = 0.5 + 0.2 * t; return Math.Exp(-Math.Pow((x - t) / w, 2)) / (w * Math.Sqrt(Math.PI)); }
static double J(double x, double t) => Rho(x, t) * (1 + 0.2 * (x - t) / (0.5 + 0.2 * t));
var x = Linspace(-2, 6, 321);
NewFigure(8, 4);
string[] colors = ["#2a78d6", "#eb6834", "#1b9e5a"];
for (int k = 0; k < 3; k++) Plot(x, x.Select(v => Rho(v, 1.5 * k)).ToArray(), colors[k], 2, label: $"t = {1.5 * k} s");
XLabel("x (m)"); YLabel("charge per metre"); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The total charge stays 1 C.

```ndsharp
static double Charge1D(double from, double to, double t, int n = 4000)
{
    double h = (to - from) / n, sum = 0;
    for (int i = 0; i < n; i++) sum += Rho(from + (i + 0.5) * h, t) * h;
    return sum;
}
foreach (var t in new[] { 0.0, 1.5, 3 }) Console.WriteLine($"t = {t} s: total {Charge1D(-20, 30, t):0.000000} C");
```

```text
t = 0 s: total 1.000000 C
t = 1.5 s: total 1.000000 C
t = 3 s: total 1.000000 C
```

## Check

Between $x=0$ and $x=2$: the rate of change of the charge equals what enters at 0 minus what leaves at 2. And (1) holds at a point.

```ndsharp
double t0 = 1, h = 1e-4;
double rate = (Charge1D(0, 2, t0 + h) - Charge1D(0, 2, t0 - h)) / (2 * h);
double net = J(0, t0) - J(2, t0);
double local = (Rho(1.3, t0 + h) - Rho(1.3, t0 - h)) / (2 * h) + (J(1.3 + h, t0) - J(1.3 - h, t0)) / (2 * h);
Console.WriteLine($"rate of change {rate:0.00000}, in minus out {net:0.00000}");
Console.WriteLine($"drho/dt + dJ/dx at x = 1.3: {Math.Abs(local):0.00000}");
Check(Math.Abs(rate - net) < 1e-5 && Math.Abs(local) < 1e-5, "continuity");
```

```text
rate of change -0.05984, in minus out -0.05984
drho/dt + dJ/dx at x = 1.3: 0.00000
```

### Answer

$\partial_t\rho + \nabla\cdot\vec J = 0$: where current flows out of a point, the charge there falls. It is not one of Maxwell's four equations, because it follows from them (3.5).

## Limits

$\rho$ and $\vec J$ are averages over many carriers. At the scale of single electrons they are sums of points.

## Exercises

1. Three wires meet at a node: 2 A and 3 A come in. What leaves by the third?
2. A steady current flows. What is $\nabla\cdot\vec J$?

### Solutions

1. 5 A.
2. Zero, since nothing changes in time.

## Summary

- $\partial_t\rho+\nabla\cdot\vec J=0$.
- Without accumulation: Kirchhoff's current law.
