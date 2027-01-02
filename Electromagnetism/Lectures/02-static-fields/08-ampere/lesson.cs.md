# 2.8 Ampère's law

**Question.** What is the circulation of the magnetic field round a loop?

**You need:** 1.2, 2.6. **You get:** Ampère's law for steady currents, and the solenoid.

## The idea

For **steady** currents

$$\oint_C\vec B\cdot d\vec l = \mu_0 I_{\text{through}}\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J \tag{1}$$

Only the current **linked** with the loop counts. Its sign follows the right hand rule. With symmetry it gives the field at once: long wire $\mu_0I/2\pi r$, long solenoid with $n$ turns per metre $\mu_0 n I$. When currents change in time it needs one more term (3.5).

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

A wire coming out of the page and three loops.

```ndsharp
V3<double> B(V3<double> p) => (Mu0 * 1 / (2 * Math.PI * (p.X * p.X + p.Y * p.Y))) * V(-p.Y, p.X);
NewFigure(6, 6);
Arrows(B, 2, 12);
Circle(0.5, color: "#eb6834", width: 2);
Plot([-1.2, 1.2, 1.2, -1.2, -1.2], [-1.2, -1.2, 1.2, 1.2, -1.2], "#1b9e5a", 2);
Circle(0.4, 1.4, 1.4, "#8250c4", 2);
Dot2(0, 0);
Frame(2);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The three circulations, in units of $\mu_0 \cdot 1$ A.

```ndsharp
double circle = LineIntegral(B, Ring(0, 0, 0.5), 0, 2 * Math.PI);
V3<double>[] corners = [V(-1.2, -1.2), V(1.2, -1.2), V(1.2, 1.2), V(-1.2, 1.2), V(-1.2, -1.2)];
double square = Enumerable.Range(0, 4).Sum(i => LineIntegral(B, t => corners[i] + t * (corners[i + 1] - corners[i]), 0, 1));
double aside = LineIntegral(B, Ring(1.4, 1.4, 0.4), 0, 2 * Math.PI);
Console.WriteLine($"circle {circle / Mu0:0.0000}, square {square / Mu0:0.0000}, loop aside {Math.Abs(aside) / Mu0:0.0000}");
```

```text
circle 1.0000, square 1.0000, loop aside 0.0000
```

## Check

A solenoid: 1000 turns, 1 m long, radius 5 cm, 1 A. Add the fields of the loops (2.6) at the centre.

```ndsharp
int turns = 1000;
double radius = 0.05, total = 0;
for (int i = 0; i < turns; i++)
{
    double z = -0.5 + (i + 0.5) / turns;
    total += Mu0 * radius * radius / (2 * Math.Pow(radius * radius + z * z, 1.5));
}
Console.WriteLine($"sum of loops {total * 1e3:0.0000} mT, mu0 n I {Mu0 * turns * 1e3:0.0000} mT");
Check(Math.Abs(total / (Mu0 * turns) - 1) < 0.01, "solenoid");
```

```text
sum of loops 1.2504 mT, mu0 n I 1.2566 mT
```

### Answer

The circulation is $\mu_0$ times the current linked with the loop: the same for the circle and the square, zero for the loop aside. With symmetry this gives the field, as Gauss's law does for charges.

## Limits

As written it holds only for steady currents. Applied to a charging capacitor it gives two different answers: 3.5 repairs it.

## Exercises

1. A loop encircles two wires with opposite currents $I$. Circulation?
2. Field inside a hollow pipe carrying current along its length?

### Solutions

1. Zero.
2. Zero: no current is linked with a loop inside.

## Summary

- $\oint\vec B\cdot d\vec l = \mu_0 I$.
- Solenoid: $B=\mu_0 nI$.
