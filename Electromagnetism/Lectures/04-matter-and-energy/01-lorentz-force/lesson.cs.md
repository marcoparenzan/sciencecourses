# 4.1 The Lorentz force

**Question.** What do the fields do to a moving charge?

**You need:** 1.1, 2.1. **You get:** the force law, and an integrator that keeps the energy.

## The idea

$$\vec F = q\,(\vec E + \vec v\times\vec B) \tag{1}$$

The magnetic part is perpendicular to the velocity: it **turns** the path and does no work. In a uniform $\vec B$, with $\vec v$ across it, the path is a circle:

$$r = \frac{mv}{|q|B},\qquad T = \frac{2\pi m}{|q|B} \tag{2}$$

The period does not depend on the speed. To follow a charge numerically, the **Boris** method rotates the velocity instead of pushing it, so the speed stays exact.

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

Units with $q/m = 1$, $B = 1$ out of the page, speed 1: a circle of radius 1. Two methods with 40 steps per turn, five turns.

```ndsharp
static (double[] X, double[] Y, T Speed) Orbit<T>(bool boris, int turns = 5, int perTurn = 40) where T : IFloatingPointIeee754<T>
{
    T two = T.CreateChecked(2), h = two * T.Pi / T.CreateChecked(perTurn);
    var b = new V3<T>(T.Zero, T.Zero, T.One);
    var r = new V3<T>(T.Zero, T.One, T.Zero);
    var v = new V3<T>(T.One, T.Zero, T.Zero);
    var xs = new List<double> { 0 };
    var ys = new List<double> { 1 };
    for (int i = 0; i < turns * perTurn; i++)
    {
        if (boris)
        {
            var t = (h / two) * b;
            var s = (two / (T.One + V3<T>.Dot(t, t))) * t;
            v += V3<T>.Cross(v + V3<T>.Cross(v, t), s);
        }
        else v += h * V3<T>.Cross(v, b);          // Euler: push along the force
        r += h * v;
        xs.Add(double.CreateChecked(r.X));
        ys.Add(double.CreateChecked(r.Y));
    }
    return (xs.ToArray(), ys.ToArray(), v.Norm);
}
var good = Orbit<double>(true);
var bad = Orbit<double>(false, turns: 2);
NewFigure(6, 6);
Plot(bad.X, bad.Y, "#eb6834", 1.5, label: "Euler, 2 turns");
Plot(good.X, good.Y, "#2a78d6", 2, label: "Boris, 5 turns");
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A proton at $10^6$ m/s in 0.1 T.

```ndsharp
double m = 1.67262192369e-27, q = 1.602176634e-19, B = 0.1, speed = 1e6;
Console.WriteLine($"radius {m * speed / (q * B) * 100:0.00} cm, period {2 * Math.PI * m / (q * B) * 1e9:0.0} ns, frequency {q * B / (2 * Math.PI * m) / 1e6:0.000} MHz");
```

```text
radius 10.44 cm, period 655.9 ns, frequency 1.525 MHz
```

## Check

The speed after five turns: Boris keeps it in every number type, Euler does not.

```ndsharp
Console.WriteLine($"Boris, float    : {Orbit<float>(true).Speed:0.0000}");
Console.WriteLine($"Boris, double   : {Orbit<double>(true).Speed:0.0000}");
Console.WriteLine($"Boris, Decimal64: {double.CreateChecked(Orbit<Decimal64>(true).Speed):0.0000}");
Console.WriteLine($"Euler, double   : {Orbit<double>(false).Speed:0.0000}");
Check(Math.Abs(Orbit<double>(true).Speed - 1) < 1e-12, "Boris keeps the speed");
```

```text
Boris, float    : 1.0000
Boris, double   : 1.0000
Boris, Decimal64: 1.0000
Euler, double   : 11.4438
```

### Answer

The electric field pushes along itself; the magnetic field pushes across the velocity and only turns it. That is why cyclotrons work with a fixed frequency, and why a plain Euler step, which pushes along the tangent and drifts outwards, invents energy.

## Limits

(2) holds far below the speed of light. An accelerating charge radiates and loses energy, ignored here.

## Exercises

1. Work done by a magnetic field in one turn?
2. How does the radius change if the speed doubles?

### Solutions

1. Zero.
2. It doubles; the period does not change.

## Summary

- $\vec F=q(\vec E+\vec v\times\vec B)$.
- Circle of radius $mv/qB$; Boris keeps the speed.
