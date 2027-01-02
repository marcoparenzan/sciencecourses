# 1.6 The map of the laws

**Question.** Lists of "the laws of electromagnetism" have eight, twelve or more entries. How many are independent?

**You need:** 1.2 to 1.5. **You get:** the plan of the course.

## The idea

The core is **four equations and one force**. In integral form, and at a point:

| Law | Integral form | Local form | Lesson |
|---|---|---|---|
| Gauss, electric | $\oint\vec E\cdot d\vec A = q/\varepsilon_0$ | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | 2.3 |
| Gauss, magnetic | $\oint\vec B\cdot d\vec A = 0$ | $\nabla\cdot\vec B=0$ | 2.7 |
| Faraday | $\oint\vec E\cdot d\vec l = -\int\partial_t\vec B\cdot d\vec A$ | $\nabla\times\vec E=-\partial_t\vec B$ | 3.3 |
| Ampère–Maxwell | $\oint\vec B\cdot d\vec l = \mu_0 I+\mu_0\varepsilon_0\int\partial_t\vec E\cdot d\vec A$ | $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ | 3.5 |
| Lorentz force | | $\vec F=q(\vec E+\vec v\times\vec B)$ | 4.1 |

The others **follow** or describe **matter**:

- Coulomb's law is the static field of a point charge (2.1); charge conservation follows from Gauss and Ampère–Maxwell (3.5);
- Poynting's theorem (energy, 4.5) and the boundary conditions (4.6) follow from the four;
- Ohm's law $\vec J=\sigma\vec E$ is a property of some materials, not a law of the fields (4.3);
- "Maxwell–Ampère" and "Ampère–Maxwell" are one equation under two names.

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

A check that ties two of the tools together: the field of a fluid that goes round and out, $\vec F=(x-y,\;x+y,\;0)$.

```ndsharp
V3<double> F(V3<double> p) => V(p.X - p.Y, p.X + p.Y);
NewFigure(6, 6);
Arrows(F, 1.6, 11);
Circle(1, color: "#eb6834", width: 2);
Frame(1.6);
Title("the outflow is flux, the turning is circulation");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The two local numbers of the field. Each of Maxwell's four equations fixes one of them, for $\vec E$ or for $\vec B$.

```ndsharp
var p0 = V(0.4, -0.3);
Console.WriteLine($"divergence {Divergence(F, p0):0.000}");
var c = Curl(F, p0);
Console.WriteLine($"curl ({c.X:0.000}, {c.Y:0.000}, {c.Z:0.000})");
```

```text
divergence 2.000
curl (0.000, 0.000, 2.000)
```

## Check

The circulation round the unit circle is the curl times the area, $2\pi$.

```ndsharp
double around = LineIntegral(F, Ring(0, 0, 1), 0, 2 * Math.PI);
Console.WriteLine($"circulation {around:0.000}");
Check(Math.Abs(around - 2 * Math.PI) < 1e-4, "Stokes on the unit disc");
```

```text
circulation 6.283
```

### Answer

Four field equations and one force law. A vector field is pinned down, with suitable conditions far away, by its divergence and its curl: that is why there are two equations for $\vec E$ and two for $\vec B$. The rest of the usual lists are consequences, special cases or properties of materials.

## Limits

This is **classical** electromagnetism. Very weak light and atoms need quantum theory. Inside materials the equations are usually written with $\vec D$ and $\vec H$ (4.6).

## Exercises

1. Which of the four equations contain a time derivative?
2. Which ones involve the sources $\rho$ and $\vec J$?

### Solutions

1. Faraday and Ampère–Maxwell.
2. Gauss electric ($\rho$) and Ampère–Maxwell ($\vec J$).

## Summary

- Four equations say how fields are made; the Lorentz force says what they do.
- Divergence and curl are the two things a law can fix.
