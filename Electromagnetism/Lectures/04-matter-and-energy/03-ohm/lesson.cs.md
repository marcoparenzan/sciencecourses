# 4.3 Ohm's law at a point

**Question.** Why is the current in a metal proportional to the field, and not ever increasing?

**You need:** 4.1. **You get:** the conductivity from a model of collisions.

## The idea

$$\vec J = \sigma\vec E \tag{1}$$

A **property of materials**, not a law of the fields. The Drude model: electrons accelerate in the field, collide after a mean time $\tau$ and start again with a random velocity. The average velocity they gain is $\vec v_d = q\vec E\tau/m$, so

$$\sigma = \frac{nq^2\tau}{m} \tag{2}$$

with $n$ electrons per m³. For a wire of length $l$ and section $A$, (1) becomes $V = RI$ with $R = l/\sigma A$.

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

One electron, made-up units: it speeds up between collisions, and each collision resets it. Collision times are drawn from a fixed sequence, so both languages see the same ones.

```ndsharp
static double Next(ref long seed) { seed = seed * 16807 % 2147483647; return seed / 2147483647.0; }
long seed = 7;
var times = new List<double> { 0 };
var speeds = new List<double> { 0 };
double now = 0;
for (int i = 0; i < 25; i++)
{
    double free = -Math.Log(Next(ref seed));
    now += free;
    times.Add(now); speeds.Add(free);
    times.Add(now); speeds.Add(0);
}
NewFigure(9, 4.5);
Plot(times.ToArray(), speeds.ToArray(), "#2a78d6", 1.5);
Plot([0, now], [1, 1], "#eb6834", 2, "--", "a tau");
XLabel("time / tau"); YLabel("velocity gained"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Looking at a random instant, the time since the last collision has mean $\tau$. Average over 100000 electrons, each with a thermal velocity a hundred times larger than the drift, which averages out.

```ndsharp
int n = 100000;
double sum = 0;
for (int i = 0; i < n; i++)
{
    double since = -Math.Log(1 - (i + 0.5) / n);          // time since the last collision, in tau
    double thermal = 2 * ((i * 0.6180339887498949) % 1) - 1;
    sum += thermal + 0.01 * since;
}
Console.WriteLine($"mean velocity {sum / n:0.00000}, a tau = 0.01000");
```

```text
mean velocity 0.01000, a tau = 0.01000
```

## Check

Copper: $n = 8.5\times10^{28}$ m⁻³, $\sigma = 5.96\times10^7$ S/m. The collision time from (2), and the drift speed at 1 A in 1 mm².

```ndsharp
double density = 8.5e28, sigma = 5.96e7, q = 1.602176634e-19, m = 9.1093837015e-31;
double tau = sigma * m / (density * q * q);
double drift = 1.0 / 1e-6 / (density * q);
Console.WriteLine($"tau = {tau:E2} s, drift {drift * 1000:0.000} mm/s, 1 m of wire: {1 / (sigma * 1e-6) * 1000:0.00} mohm");
Check(tau > 2e-14 && tau < 3e-14, "tau about 25 fs");
```

```text
tau = 2.49E-014 s, drift 0.073 mm/s, 1 m of wire: 16.78 mohm
```

### Answer

Collisions take away what the field gives: on average an electron keeps the acceleration of one free time, $a\tau$, so the current is proportional to the field. The drift is less than a tenth of a millimetre per second; the signal is fast because the **field** travels along the wire, not the electrons.

## Limits

The model gives the right form, not the right $\tau$ or its temperature dependence, which need quantum theory. Diodes, gases and superconductors do not obey (1).

## Exercises

1. Resistance of 10 m of copper, 2.5 mm²?
2. What happens to $\sigma$ if collisions become twice as frequent?

### Solutions

1. $10/(5.96\times10^7\cdot 2.5\times10^{-6}) \approx 67$ mΩ.
2. It halves.

## Summary

- $\vec J=\sigma\vec E$ is a material property.
- $\sigma = nq^2\tau/m$; drift speeds are tiny.
