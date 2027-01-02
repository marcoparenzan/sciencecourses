# 1.1 A field: a value at every point

**Question.** The laws of electromagnetism speak of E and B. What kind of object are they, and how can one be drawn?

**You need:** vectors, functions of several variables. **You get:** two ways to draw a field.

## The idea

A **field** assigns a value to every point of space. Temperature is a scalar field; the wind is a **vector field**. Electromagnetism has two vector fields:

- $\vec E(\vec r, t)$, the **electric field**: the force on a unit charge at rest;
- $\vec B(\vec r, t)$, the **magnetic field**: what bends the path of a moving charge.

The whole theory says how charges and currents make these fields (Maxwell's equations, parts 2 and 3) and how the fields push charges (the Lorentz force, part 4).

A field is drawn with **arrows** (the direction at the points of a grid) or with **field lines** (curves that follow the field at every point):

$$\frac{d\vec r}{ds} = \frac{\vec F(\vec r)}{|\vec F(\vec r)|} \tag{1}$$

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

A made-up plane field with a swirl and an outflow, $\vec F = (x - y,\; x + y)$.

```ndsharp
V3<double> F(V3<double> p) => V(p.X - p.Y, p.X + p.Y);
NewFigure(6, 6);
Arrows(F, 2);
for (int k = 0; k < 6; k++) FieldLine(F, 0.15 * Math.Cos(k * Math.PI / 3), 0.15 * Math.Sin(k * Math.PI / 3), 2);
Frame(2);
Title("arrows and six field lines");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The arrows of the picture all have the same length: the **strength** is lost. It is a separate number at each point.

```ndsharp
foreach (var p in new[] { V(0, 0), V(1, 0), V(1, 1), V(2, 2) })
{
    var f = F(p);
    Console.WriteLine($"at ({p.X}, {p.Y}): F = ({f.X}, {f.Y}), strength {f.Norm:0.000}");
}
```

```text
at (0, 0): F = (0, 0), strength 0.000
at (1, 0): F = (1, 1), strength 1.414
at (1, 1): F = (0, 2), strength 2.000
at (2, 2): F = (0, 4), strength 4.000
```

## Check

The same vector type works with binary and decimal numbers: it is written once, with **generic math**. The length of $(1,1)$ is $\sqrt2$.

```ndsharp
static void Length<T>() where T : IFloatingPointIeee754<T>
{
    var v = new V3<T>(T.One, T.One, T.Zero);
    Console.WriteLine($"{typeof(T).Name,-9} {v.Norm}");
}
Length<float>(); Length<double>(); Length<Decimal32>(); Length<Decimal64>(); Length<Decimal128>();
Check(Math.Abs(V(1, 1).Norm - Math.Sqrt(2)) < 1e-15, "length of (1, 1)");
```

```text
Single    1.4142135
Double    1.4142135623730951
Decimal32 1.414214
Decimal64 1.414213562373095
Decimal128 1.414213562373095048801688724209698
```

### Answer

$\vec E$ and $\vec B$ are vector fields: three numbers at every point and instant. Arrows show the direction on a grid, field lines show how the directions join up. Neither shows everything: in this picture the strength grows with the distance from the centre, and only the table says so.

## Limits

A field line picture depends on where the lines are started. Dense lines mean a strong field only when the lines are chosen with that rule, as for point charges in three dimensions (2.2). The plane drawings of this course are **slices** of a field in space.

## Exercises

1. Where is $\vec F = (x - y, x + y)$ zero?
2. What are the field lines of $\vec F = (x, y)$?

### Solutions

1. $x = y$ and $x = -y$ together: only at the origin.
2. The half lines leaving the origin.

## Summary

- A field is a function of position; $\vec E$ and $\vec B$ are vector fields.
- Arrows give the direction at points, field lines follow it.
- In C# the vector is `V3<T>`, for any IEEE type.
