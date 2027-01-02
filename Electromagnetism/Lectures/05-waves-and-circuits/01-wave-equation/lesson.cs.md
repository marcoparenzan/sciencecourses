# 5.1 From the equations to waves

**Question.** Why do Maxwell's equations give waves, and how fast are they?

**You need:** 3.6. **You get:** the wave equation, and a simulation of it.

## The idea

For fields that depend only on $x$, with $\vec E = E_y\hat y$ and $\vec B = B_z\hat z$, the two curl equations read

$$\frac{\partial E_y}{\partial x} = -\frac{\partial B_z}{\partial t},\qquad\frac{\partial B_z}{\partial x} = -\mu_0\varepsilon_0\frac{\partial E_y}{\partial t} \tag{1}$$

Differentiate the first in $x$, use the second:

$$\frac{\partial^2E_y}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2E_y}{\partial t^2},\qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \tag{2}$$

Any shape $f(x-ct)$ solves it: it travels without changing. To simulate, (1) is stepped on two grids shifted by half a cell.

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

A pulse moving right, at three moments. Units with $c=1$, cells of size 1, half a cell of time per step.

```ndsharp
// Ey and c Bz on two grids half a cell apart, stepped in turn (the Yee scheme). c = 1, dx = 1, dt = courant.
static (double[] E, double[] H) Wave(double[] eps, double courant, int steps, double centre, double width)
{
    int n = eps.Length;
    var e = new double[n];
    var h = new double[n];
    for (int i = 0; i < n; i++)
    {
        e[i] = Math.Exp(-Math.Pow((i - centre) / width, 2));
        // the magnetic field half a step later and half a cell further: a pulse moving to the right
        h[i] = Math.Exp(-Math.Pow((i + 0.5 - centre - courant / 2) / width, 2)) * Math.Sqrt(eps[i]);
    }
    for (int s = 0; s < steps; s++)
    {
        for (int i = 1; i < n; i++) e[i] -= courant / eps[i] * (h[i] - h[i - 1]);
        for (int i = 0; i < n - 1; i++) h[i] -= courant * (e[i + 1] - e[i]);
    }
    return (e, h);
}
var vacuum = Full(400, 1);
NewFigure(9, 4);
string[] colors = ["#2a78d6", "#eb6834", "#1b9e5a"];
for (int k = 0; k < 3; k++) Plot(Linspace(0, 399, 400), Wave(vacuum, 0.5, 200 * k, 60, 12).E, colors[k], 2, label: $"{200 * k} steps");
XLabel("cell"); YLabel("E"); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The position of the peak gives the speed: cells travelled over time.

```ndsharp
static int Peak(double[] v) => Array.IndexOf(v, v.Max());
int start = Peak(Wave(vacuum, 0.5, 0, 60, 12).E), end = Peak(Wave(vacuum, 0.5, 400, 60, 12).E);
Console.WriteLine($"peak from {start} to {end}: speed {(end - start) / (400 * 0.5):0.000} c");
```

```text
peak from 60 to 260: speed 1.000 c
```

## Check

The number behind $c$, in several types: $1/\sqrt{\mu_0\varepsilon_0}$.

```ndsharp
static void Speed<T>() where T : IFloatingPointIeee754<T>
{
    T mu = T.CreateChecked(1.25663706212e-6), eps = T.CreateChecked(8.8541878128e-12);
    Console.WriteLine($"{typeof(T).Name,-9} c = {double.CreateChecked(T.One / T.Sqrt(mu * eps)):0} m/s");
}
Speed<float>(); Speed<double>(); Speed<Decimal32>(); Speed<Decimal64>();
Check(Math.Abs(1 / Math.Sqrt(Mu0 * Eps0) - C0) < 1, "speed of light");
```

```text
Single    c = 299792480 m/s
Double    c = 299792458 m/s
Decimal32 c = 299792500 m/s
Decimal64 c = 299792458 m/s
```

### Answer

A changing $\vec B$ makes a curling $\vec E$, a changing $\vec E$ a curling $\vec B$: the two feed each other and the disturbance moves on, at $1/\sqrt{\mu_0\varepsilon_0} = 299\,792\,458$ m/s. Light is this. The number has nine digits: a type that holds about seven, such as `float` or `Decimal32`, gets the last ones wrong.

## Limits

The grid is exact in one dimension only when $c\,dt = dx$; with $0.5$, as here, short wavelengths travel slightly slower than long ones (numerical dispersion).

## Exercises

1. What does $f(x+ct)$ describe?
2. What happens to the simulation if $c\,dt > dx$?

### Solutions

1. A wave moving towards $-x$.
2. It grows without bound: information cannot cross more than one cell per step.

## Summary

- The curl equations give the wave equation.
- $c=1/\sqrt{\mu_0\varepsilon_0}$.
