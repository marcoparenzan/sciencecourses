# 4.6 At an interface: boundary conditions

**Question.** What happens to the fields where one material meets another?

**You need:** 1.4, 1.5, 2.3. **You get:** the four boundary conditions, checked with image charges.

## The idea

In materials use $\vec D = \varepsilon_0\varepsilon_r\vec E$ and $\vec H = \vec B/\mu_0\mu_r$. Apply the four laws to a flat box and a flat loop across the surface, with $\hat n$ from side 1 to side 2:

$$\hat n\cdot(\vec D_2-\vec D_1)=\rho_s,\quad\hat n\cdot(\vec B_2-\vec B_1)=0,\quad\hat n\times(\vec E_2-\vec E_1)=0,\quad\hat n\times(\vec H_2-\vec H_1)=\vec J_s \tag{1}$$

$\rho_s$ and $\vec J_s$ are the **free** surface charge and current. Between two insulators both are zero: tangential $E$ and normal $D$ are continuous, so field lines bend.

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

A charge in air above a material with $\varepsilon_r = 4$. The exact field uses **image charges**: above, the charge plus an image below; below, a weakened charge at the original place.

```ndsharp
double e1 = 1, e2 = 4, q = 1e-9;
var source = Charge(q, V(0, 1));
var image = Charge(q * (e1 - e2) / (e1 + e2), V(0, -1));
var below = Charge(2 * q / (e1 + e2), V(0, 1));
V3<double> E(V3<double> p) => p.Y >= 0 ? source(p) + image(p) : below(p);
NewFigure(7, 7);
for (int k = 0; k < 16; k++) FieldLine(E, 0.08 * Math.Cos((k + 0.5) * Math.PI / 8), 1 + 0.08 * Math.Sin((k + 0.5) * Math.PI / 8), 3);
Plot([-3, 3], [0, 0], "#eb6834", 2);
Dot2(0, 1);
Text(-2.8, 0.15, "eps 1");
Text(-2.8, -0.35, "eps 4");
Frame(3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Just above and just below three points of the surface.

```ndsharp
foreach (var x in new[] { 0.5, 1.0, 2 })
{
    var up = source(V(x, 0)) + image(V(x, 0));
    var down = below(V(x, 0));
    Console.WriteLine($"x = {x}: Et {up.X:0.0000} | {down.X:0.0000}   eps En {e1 * up.Y:0.0000} | {e2 * down.Y:0.0000}");
}
```

```text
x = 0.5: Et 1.2862 | 1.2862   eps En -10.2895 | -10.2895
x = 1: Et 1.2710 | 1.2710   eps En -5.0841 | -5.0841
x = 2: Et 0.6431 | 0.6431   eps En -1.2862 | -1.2862
```

## Check

The refraction of the field lines: $\tan\theta_2/\tan\theta_1 = \varepsilon_2/\varepsilon_1$, angles from the normal.

```ndsharp
var above = source(V(1, 0)) + image(V(1, 0));
var inside = below(V(1, 0));
double bend = (inside.X / inside.Y) / (above.X / above.Y);
Console.WriteLine($"tan ratio {bend:0.000}, eps2 / eps1 = {e2 / e1:0.000}");
Check(Math.Abs(bend - e2 / e1) < 1e-9, "refraction of E");
```

```text
tan ratio 4.000, eps2 / eps1 = 4.000
```

### Answer

The tangential part of $\vec E$ and the normal part of $\vec D$ pass unchanged (with no free charge), so the normal part of $\vec E$ jumps and the lines bend away from the normal on the side of larger $\varepsilon$. The same conditions, applied to waves, give reflection and refraction (5.3).

## Limits

$\varepsilon_r$ is treated as a constant; real materials depend on frequency and sometimes on direction.

## Exercises

1. Field just inside a perfect conductor, and tangential field just outside?
2. $\vec B$ at the interface between two non magnetic materials without surface current?

### Solutions

1. Zero, and zero: $\vec E$ leaves a conductor at right angles.
2. Continuous, both components.

## Summary

- Normal $D$, normal $B$, tangential $E$ and $H$: continuous without free surface charge or current.
- Field lines refract.
