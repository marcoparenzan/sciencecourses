# 4.2 Crossed fields: drift and velocity selector

**Question.** A charge in an electric and a magnetic field at right angles goes sideways. Why?

**You need:** 4.1. **You get:** the E×B drift and the velocity selector.

## The idea

With uniform $\vec E\perp\vec B$, there is a velocity at which the two forces cancel:

$$\vec v_d = \frac{\vec E\times\vec B}{B^2},\qquad |v_d| = E/B \tag{1}$$

Any motion is that **drift** plus a circle. The drift is the same for all charges, of either sign and any mass. A charge entering with exactly $v = E/B$ goes straight: a **velocity selector**.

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

Units with $q/m=1$: $E = 0.5$ upwards, $B = 1$ out of the page. Three initial speeds.

```ndsharp
static (double[] X, double[] Y) Path(double v0, int turns = 3, int perTurn = 200)
{
    double h = 2 * Math.PI / perTurn;
    V3<double> e = V(0, 0.5), b = V(0, 0, 1), r = V(0, 0), v = V(v0, 0);
    var t = (h / 2) * b;
    var s = (2 / (1 + Dot(t, t))) * t;
    var xs = new List<double> { 0 };
    var ys = new List<double> { 0 };
    for (int i = 0; i < turns * perTurn; i++)
    {
        var minus = v + (h / 2) * e;
        var plus = minus + Cross(minus + Cross(minus, t), s);
        v = plus + (h / 2) * e;
        r += h * v;
        xs.Add(r.X);
        ys.Add(r.Y);
    }
    return (xs.ToArray(), ys.ToArray());
}
NewFigure(10, 4);
var colors = new[] { "#2a78d6", "#1b9e5a", "#eb6834" };
var speeds = new[] { 0.0, 0.5, 1.0 };
for (int k = 0; k < 3; k++) { var path = Path(speeds[k]); Plot(path.X, path.Y, colors[k], 2, label: $"v0 = {speeds[k]}"); }
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The mean velocity along $x$ over three turns, against $E/B = 0.5$.

```ndsharp
foreach (var v0 in speeds)
{
    var path = Path(v0);
    Console.WriteLine($"v0 = {v0}: mean drift {path.X[^1] / (3 * 2 * Math.PI):0.000}, height {Math.Max(Math.Abs(path.Y.Max()), Math.Abs(path.Y.Min())):0.000}");
}
```

```text
v0 = 0: mean drift 0.500, height 1.000
v0 = 0.5: mean drift 0.500, height 0.000
v0 = 1: mean drift 0.500, height 1.000
```

## Check

A selector with $E = 10^5$ V/m and $B = 0.1$ T passes $10^6$ m/s: there the force is zero.

```ndsharp
var force = V(0, 1e5) + Cross(V(1e6, 0), V(0, 0, 0.1));
Console.WriteLine($"force per coulomb at E/B: {force.Norm:0.000} V/m");
var drift = (1 / 0.01) * Cross(V(0, 1e5), V(0, 0, 0.1));
Console.WriteLine($"E x B / B^2 = ({drift.X:0}, {drift.Y:0}) m/s");
Check(force.Norm < 1e-9 && Math.Abs(drift.X - 1e6) < 1e-6, "selector");
```

```text
force per coulomb at E/B: 0.000 V/m
E x B / B^2 = (1000000, 0) m/s
```

### Answer

Where the electric field speeds the charge up, its circle gets wider, where it slows it down, narrower: the circle does not close and moves sideways, at $E/B$. The same drift for ions and electrons moves whole plasmas.

## Limits

With $E > cB$ the drift would exceed the speed of light: then there is no drift frame and the charge keeps accelerating.

## Exercises

1. Does a negative charge drift the other way?
2. Speed selected by 300 V/m and 1 mT?

### Solutions

1. No: $q$ does not appear in (1).
2. $3\times10^5$ m/s.

## Summary

- Drift $\vec E\times\vec B/B^2$, independent of charge and mass.
- Straight path only at $v=E/B$.
