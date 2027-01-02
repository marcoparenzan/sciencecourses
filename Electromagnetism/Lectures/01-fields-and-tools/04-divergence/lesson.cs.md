# 1.4 Divergence: what is born at a point

**Question.** The flux out of a closed surface is a fact about the whole surface. Is there a local version?

**You need:** 1.3. **You get:** the divergence and the divergence theorem.

## The idea

Take a very small volume round a point. The flux out of it, **per unit volume**, is the **divergence**:

$$\nabla\cdot\vec F = \lim_{V\to 0}\frac{1}{V}\oint_{\partial V}\vec F\cdot d\vec A = \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z} \tag{1}$$

Positive: a source. Negative: a sink. Zero: what enters leaves.

Adding small volumes, the inner faces cancel in pairs and only the outer surface remains. This is the **divergence theorem**:

$$\oint_{\partial V}\vec F\cdot d\vec A = \int_V \nabla\cdot\vec F\,dV \tag{2}$$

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

The field $\vec F = (x^2, 0, 0)$ grows with $x$: more leaves a small box than enters it.

```ndsharp
V3<double> F(V3<double> p) => V(p.X * p.X, 0);
var x = Linspace(0, 2, 101);
NewFigure(7, 4);
Plot(x, x.Select(v => v * v).ToArray(), "#2a78d6", 2, label: "F_x = x^2");
Plot(x, x.Select(v => 2 * v).ToArray(), "#eb6834", 2, label: "divergence = 2x");
XLabel("x"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Flux out of a small sphere round $(1,0,0)$, divided by its volume, as the sphere shrinks.

```ndsharp
foreach (var radius in new[] { 0.5, 0.1, 0.01 })
{
    double volume = 4 * Math.PI * radius * radius * radius / 3;
    Console.WriteLine($"radius {radius,4}: flux / volume = {SphereFlux(F, V(1, 0), radius) / volume:0.000}");
}
Console.WriteLine($"derivative at the point: {Divergence(F, V(1, 0)):0.000}");
```

```text
radius  0.5: flux / volume = 2.000
radius  0.1: flux / volume = 2.000
radius 0.01: flux / volume = 2.000
derivative at the point: 2.000
```

## Check

The theorem on the cube $[0,1]^3$ for $\vec F=(x^2,0,0)$: only the faces $x=0$ and $x=1$ count, and $\int 2x\,dV = 1$.

```ndsharp
double right = Flux(F, (u, v) => V(1, u, v), 0, 1, 0, 1), left = Flux(F, (u, v) => V(0, v, u), 0, 1, 0, 1);
double inside = 0;
int n = 40;
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
        for (int k = 0; k < n; k++)
            inside += Divergence(F, V((i + 0.5) / n, (j + 0.5) / n, (k + 0.5) / n)) / (n * n * n);
Console.WriteLine($"flux {right + left:0.000}, volume integral {inside:0.000}");
Check(Math.Abs(right + left - inside) < 1e-6, "divergence theorem");
```

```text
flux 1.000, volume integral 1.000
```

### Answer

The local version of the flux is the divergence: flux per unit volume, computed with three derivatives. The divergence theorem turns every law about a closed surface into a law at each point, and back.

## Limits

The limit needs a field with derivatives. At a point charge the field is not defined: the divergence is zero around it, and all the flux comes from the point itself (2.3).

## Exercises

1. Divergence of $(x,y,z)$?
2. Divergence of $(-y,x,0)$?

### Solutions

1. 3.
2. 0: it only goes round.

## Summary

- $\nabla\cdot\vec F$ is the flux out per unit volume.
- Divergence theorem: surface flux equals the sum of the divergence inside.
