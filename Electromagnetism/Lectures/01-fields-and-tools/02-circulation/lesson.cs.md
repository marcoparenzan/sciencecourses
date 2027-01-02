# 1.2 Along a path: line integrals and circulation

**Question.** Half of the laws contain a sum along a closed curve. What does it measure?

**You need:** 1.1. **You get:** the line integral and the circulation, computed.

## The idea

Cut a path into small steps $d\vec l$. At each one take the part of the field **along** the step, and add:

$$\int_C \vec F \cdot d\vec l \approx \sum_i \vec F(\vec r_{i+1/2}) \cdot (\vec r_{i+1} - \vec r_i) \tag{1}$$

If $\vec F$ is a force, this is the work. On a **closed** path it is the **circulation** $\oint_C \vec F\cdot d\vec l$: how much the field goes round.

A field that is the gradient of a potential, $\vec F = \nabla f$, gives $f(\text{end}) - f(\text{start})$: the path does not matter and the circulation is zero.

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

Two fields and the unit circle: one goes round, one goes out.

```ndsharp
V3<double> Swirl(V3<double> p) => V(-p.Y, p.X);
V3<double> Out(V3<double> p) => V(p.X, p.Y);
NewFigure(10, 5);
Subplot(1, 2, 1); Arrows(Swirl, 1.6, 11); Circle(1, color: "#eb6834", width: 2); Frame(1.6); Title("swirl (-y, x)");
Subplot(1, 2, 2); Arrows(Out, 1.6, 11); Circle(1, color: "#eb6834", width: 2); Frame(1.6); Title("outflow (x, y)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Circulation round circles of three radii.

```ndsharp
foreach (var radius in new[] { 0.5, 1.0, 2.0 })
{
    double s = LineIntegral(Swirl, Ring(0, 0, radius), 0, 2 * Math.PI);
    double o = LineIntegral(Out, Ring(0, 0, radius), 0, 2 * Math.PI);
    Console.WriteLine($"radius {radius}: swirl {s:0.000} (2 pi r^2 = {2 * Math.PI * radius * radius:0.000}), outflow {Math.Abs(o):0.000}");
}
```

```text
radius 0.5: swirl 1.571 (2 pi r^2 = 1.571), outflow 0.000
radius 1: swirl 6.283 (2 pi r^2 = 6.283), outflow 0.000
radius 2: swirl 25.133 (2 pi r^2 = 25.133), outflow 0.000
```

## Check

$(x,y) = \nabla\,\frac{x^2+y^2}{2}$, so from $(1,0)$ to $(0,2)$ any path gives $\frac{4-1}{2} = 1.5$.

```ndsharp
V3<double> Straight(double t) => V(1 - t, 2 * t);
V3<double> Corner(double t) => t < 0.5 ? V(1 - 2 * t, 0) : V(0, 4 * t - 2);
double a = LineIntegral(Out, Straight, 0, 1), b = LineIntegral(Out, Corner, 0, 1);
Console.WriteLine($"straight {a:0.000}, through the origin {b:0.000}");
Check(Math.Abs(a - 1.5) < 1e-6 && Math.Abs(b - 1.5) < 1e-6, "the path does not matter");
```

```text
straight 1.500, through the origin 1.500
```

### Answer

The circulation measures how much the field runs along the loop. The swirl has circulation $2\pi r^2$, twice the area of the circle (1.5 explains the 2); the outflow has none, whatever the radius. Faraday's law and Ampère's law are statements about circulations, of $\vec E$ and of $\vec B$.

## Limits

The sum is an approximation: halving the step divides the error by about four on a smooth path. A corner or a field that blows up on the path needs more care.

## Exercises

1. What is the circulation of a constant field round any closed path?
2. What happens to the integral if the path is walked backwards?

### Solutions

1. Zero: a constant field is the gradient of $\vec F\cdot\vec r$.
2. It changes sign.

## Summary

- $\int_C \vec F\cdot d\vec l$ adds the part of the field along the path.
- Round a closed path it is the circulation.
- Gradient fields have zero circulation.
