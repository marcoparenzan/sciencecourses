# 2.2 Superposition and the dipole

**Question.** How is the field of several charges found, and what does a pair $+q$, $-q$ look like from far away?

**You need:** 2.1. **You get:** superposition and the field of a dipole.

## The idea

The fields of several charges **add**:

$$\vec E(\vec r) = \sum_i K q_i\,\frac{\vec r-\vec r_i}{|\vec r-\vec r_i|^3} \tag{1}$$

This is **superposition**, an experimental fact that makes the equations linear. Two charges $\pm q$ at a distance $d$ are a **dipole**, of moment $p = qd$. Far away ($r \gg d$) their fields almost cancel:

$$E_{\text{axis}} \approx \frac{2Kp}{r^3},\qquad E_{\text{side}}\approx\frac{Kp}{r^3} \tag{2}$$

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

$+1$ nC at $x=-0.5$ m, $-1$ nC at $x=+0.5$ m.

```ndsharp
var plus = Charge(1e-9, V(-0.5, 0));
var minus = Charge(-1e-9, V(0.5, 0));
V3<double> E(V3<double> p) => plus(p) + minus(p);
NewFigure(6, 6);
Arrows(E, 2, 12);
for (int k = 0; k < 12; k++) FieldLine(E, -0.5 + 0.1 * Math.Cos((k + 0.5) * Math.PI / 6), 0.1 * Math.Sin((k + 0.5) * Math.PI / 6), 2);
Dot2(-0.5, 0, "#eb6834"); Dot2(0.5, 0, "#2a78d6");
Frame(2);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The field far away, against the approximations (2). Here $p = 10^{-9}\cdot 1$ C m.

```ndsharp
double moment = 1e-9;
foreach (var r in new[] { 2.0, 10, 50 })
{
    double axis = E(V(r, 0)).Norm, side = E(V(0, r)).Norm;
    Console.WriteLine($"r = {r,2} m: axis {axis / (2 * K * moment / (r * r * r)):0.0000}, side {side / (K * moment / (r * r * r)):0.0000} of the approximation");
}
```

```text
r =  2 m: axis 1.1378, side 0.9131 of the approximation
r = 10 m: axis 1.0050, side 0.9963 of the approximation
r = 50 m: axis 1.0002, side 0.9999 of the approximation
```

## Check

Ten times further, the dipole field is a thousand times weaker.

```ndsharp
double drop = E(V(20, 0)).Norm / E(V(200, 0)).Norm;
Console.WriteLine($"ratio {drop:0.0}");
Check(Math.Abs(drop - 1000) < 2, "inverse cube");
```

```text
ratio 1001.2
```

### Answer

Add the fields of the single charges. A dipole seen from far away has a field that falls as $1/r^3$, twice as strong along its axis as to the side. Molecules such as water are dipoles: this is why neutral matter still interacts electrically.

## Limits

(2) is an approximation: at $r=2d$ it is off by more than ten per cent on the axis. Near the charges only the sum (1) is right.

## Exercises

1. Field at the midpoint of two equal charges $+q$?
2. In which direction does the dipole field point on the side axis?

### Solutions

1. Zero: the two fields cancel.
2. Opposite to the dipole moment (which points from $-q$ to $+q$).

## Summary

- Fields add.
- A dipole has $p=qd$ and a far field in $1/r^3$.
