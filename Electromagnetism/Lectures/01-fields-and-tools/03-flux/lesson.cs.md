# 1.3 Through a surface: flux

**Question.** Gauss's laws speak of the flux through a closed surface. How is a flux computed?

**You need:** 1.1. **You get:** the flux through flat and curved surfaces.

## The idea

Flux counts how much of a field crosses a surface. Cut the surface into small pieces of area $dA$ with normal $\hat n$, take the part of the field **along the normal**, and add:

$$\Phi = \int_S \vec F\cdot d\vec A = \int_S \vec F\cdot\hat n\,dA \tag{1}$$

If $\vec F$ is the velocity of water, $\Phi$ is litres per second. A uniform field through a flat surface of area $A$ tilted by $\theta$ gives $\Phi = F A\cos\theta$. For a closed surface the normal points **out**.

With a surface $\vec s(u,v)$, the piece of area with its normal is $d\vec A = \partial_u\vec s \times \partial_v \vec s \; du\,dv$.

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

The flux of a uniform field through a tilted square: only the shadow of the square across the field counts.

```ndsharp
NewFigure(6, 5);
for (int k = -3; k <= 3; k++) Arrow(3.2, 0, "#8c8c8c", -1.6, 0.4 * k, width: 1);
double tilt = Math.PI / 3;
Plot([-Math.Sin(tilt), Math.Sin(tilt)], [-Math.Cos(tilt), Math.Cos(tilt)], "#2a78d6", 3, label: "surface");
Arrow(0.9 * Math.Cos(tilt), -0.9 * Math.Sin(tilt), "#eb6834", label: "normal");
Frame(1.8);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A field of strength 1 along $x$, a unit square tilted by several angles.

```ndsharp
V3<double> Uniform(V3<double> p) => V(1, 0);
foreach (var degrees in new[] { 0, 30, 60, 90 })
{
    double a = degrees * Math.PI / 180;
    double phi = Flux(Uniform, (u, v) => V(-u * Math.Sin(a), u * Math.Cos(a), v), 0, 1, 0, 1);
    Console.WriteLine($"angle {degrees,2}: flux {(Math.Abs(phi) < 1e-9 ? 0 : phi):0.000}, cosine {(Math.Abs(Math.Cos(a)) < 1e-9 ? 0 : Math.Cos(a)):0.000}");
}
```

```text
angle  0: flux 1.000, cosine 1.000
angle 30: flux 0.866, cosine 0.866
angle 60: flux 0.500, cosine 0.500
angle 90: flux 0.000, cosine 0.000
```

## Check

Through a **closed** sphere: the field $(x,y,z)$ is normal to it everywhere, so the flux is $r \cdot 4\pi r^2$. A uniform field enters on one side and leaves on the other.

```ndsharp
V3<double> Radial(V3<double> p) => p;
double r = 1.5, radial = SphereFlux(Radial, V(0, 0), r), through = SphereFlux(Uniform, V(0, 0), r);
Console.WriteLine($"radial field {radial:0.00}, expected {4 * Math.PI * r * r * r:0.00}");
Console.WriteLine($"uniform field {Math.Abs(through):0.000}");
Check(Math.Abs(radial - 4 * Math.PI * r * r * r) < 0.01 && Math.Abs(through) < 1e-6, "flux through a sphere");
```

```text
radial field 42.40, expected 42.41
uniform field 0.000
```

### Answer

Flux is the sum of the normal component times area. Tilting the surface scales it by the cosine of the angle; through a closed surface, what enters counts negative and what leaves positive. A uniform field gives zero through any closed surface.

## Limits

An open surface has two sides, and the sign depends on which normal is chosen. Surfaces with corners are computed face by face.

## Exercises

1. Flux of the uniform field through a unit square parallel to it?
2. What is the flux of $(x,y,z)$ through a sphere of radius 2?

### Solutions

1. Zero.
2. $4\pi\cdot 2^3 = 32\pi$.

## Summary

- Flux adds the normal component over a surface.
- Closed surfaces use the outward normal.
- Net flux through a closed surface is what is produced inside (1.4).
