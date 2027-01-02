# 5.2 Plane waves: energy and polarisation

**Question.** How strong are the fields of sunlight, and what is polarisation?

**You need:** 4.5, 5.1. **You get:** the relations between E, B, intensity and polarisation.

## The idea

In a plane wave $\vec E$, $\vec B$ and the direction of travel $\hat k$ are mutually perpendicular, and

$$B = \frac Ec,\qquad\vec S = \frac{\vec E\times\vec B}{\mu_0},\qquad I = \langle S\rangle = \frac{\varepsilon_0cE_0^2}{2} \tag{1}$$

**Polarisation** is the path of the tip of $\vec E$ at a fixed point. With $E_y = a\cos\omega t$ and $E_z = b\cos(\omega t-\delta)$: a line if $\delta=0$, a circle if $\delta = 90°$ and $a=b$, otherwise an ellipse.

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

The tip of $\vec E$ seen looking along the direction of travel.

```ndsharp
var wt = Linspace(0, 2 * Math.PI, 181);
var deltas = new[] { 0.0, 45, 90 };
var names = new[] { "linear", "elliptic", "circular" };
NewFigure(10, 3.6);
for (int k = 0; k < 3; k++)
{
    double d = deltas[k] * Math.PI / 180;
    Subplot(1, 3, k + 1);
    Plot(wt.Select(Math.Cos).ToArray(), wt.Select(s => Math.Cos(s - d)).ToArray(), "#2a78d6", 2);
    Frame(1.2);
    Title(names[k]);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Sunlight above the atmosphere: about 1361 W/m². Treated as one wave, the amplitudes, and the pressure $I/c$ on a black surface.

```ndsharp
double I = 1361, E0 = Math.Sqrt(2 * I / (Eps0 * C0));
Console.WriteLine($"E0 = {E0:0} V/m, B0 = {E0 / C0 * 1e6:0.00} uT, pressure {I / C0 * 1e6:0.00} uPa");
```

```text
E0 = 1013 V/m, B0 = 3.38 uT, pressure 4.54 uPa
```

## Check

The average of $|\vec S|$ over a period equals (1), and the electric and magnetic energies are equal.

```ndsharp
int n = 1000;
double mean = 0;
for (int i = 0; i < n; i++)
{
    double phase = 2 * Math.PI * i / n;
    var e = V(0, E0 * Math.Cos(phase));
    var b = V(0, 0, E0 / C0 * Math.Cos(phase));
    mean += ((1 / Mu0) * Cross(e, b)).X / n;
}
Console.WriteLine($"mean S = {mean:0.0} W/m2");
Console.WriteLine($"u_E = {Eps0 * E0 * E0 / 2 * 1e6:0.000} uJ/m3, u_B = {Math.Pow(E0 / C0, 2) / (2 * Mu0) * 1e6:0.000} uJ/m3");
Check(Math.Abs(mean - I) < 0.01, "intensity");
```

```text
mean S = 1361.0 W/m2
u_E = 4.540 uJ/m3, u_B = 4.540 uJ/m3
```

### Answer

About 1 kV/m and 3.4 µT, with a pressure of a few micropascals: weak in force, large in power. Polarisation is how the direction of $\vec E$ moves in time; the intensity does not see it, a polariser does.

## Limits

Sunlight is not one wave: it is a mixture of frequencies and polarisations with random phases. The numbers are root mean equivalents.

## Exercises

1. How does $E_0$ change if the intensity falls to a quarter?
2. Why is the pressure on a mirror twice as large?

### Solutions

1. It halves.
2. The momentum of the wave is reversed, not just absorbed.

## Summary

- $\vec E\perp\vec B\perp\hat k$, $E=cB$.
- $I=\varepsilon_0cE_0^2/2$.
