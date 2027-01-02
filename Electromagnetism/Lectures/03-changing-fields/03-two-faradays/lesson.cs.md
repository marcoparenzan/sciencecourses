# 3.3 Moving loops and changing fields

**Question.** A voltage appears when the loop moves and when the field changes. Is it the same physics?

**You need:** 1.5, 3.2. **You get:** motional emf and the induced electric field.

## The idea

Two mechanisms, one flux rule:

- the **conductor moves** in a fixed field: its charges feel $q\,\vec v\times\vec B$, and $\mathcal E = \oint(\vec v\times\vec B)\cdot d\vec l$;
- the **field changes** and nothing moves: there must be an electric field,

$$\oint_{\partial S}\vec E\cdot d\vec l = -\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec E = -\frac{\partial\vec B}{\partial t} \tag{1}$$

(1) is the **Maxwell–Faraday** equation. It holds with or without a wire. Faraday's law for circuits (3.2) is (1) plus the motional part.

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

Inside a long solenoid of radius 1 m the field grows at 1 T/s, outside it is zero. The induced $\vec E$ circles the axis.

```ndsharp
V3<double> E(V3<double> p)
{
    double r = Math.Sqrt(p.X * p.X + p.Y * p.Y), factor = r < 1 ? 0.5 : 0.5 / (r * r);
    return factor * V(p.Y, -p.X);
}
NewFigure(6, 6);
Arrows(E, 2, 12);
Circle(1, color: "#eb6834", width: 2);
Frame(2);
Title("induced E when B (out of the page) grows");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The curl is $-dB/dt$ inside and zero outside, yet the circulation outside is not zero: the loop surrounds the changing flux.

```ndsharp
Console.WriteLine($"curl inside  (r = 0.5): {Curl(E, V(0.5, 0)).Z:0.000}");
Console.WriteLine($"curl outside (r = 1.5): {Math.Abs(Curl(E, V(1.5, 0)).Z):0.000}");
foreach (var r in new[] { 0.5, 1.5, 3 })
    Console.WriteLine($"circulation at r = {r}: {LineIntegral(E, Ring(0, 0, r), 0, 2 * Math.PI):0.000}");
```

```text
curl inside  (r = 0.5): -1.000
curl outside (r = 1.5): 0.000
circulation at r = 0.5: -0.785
circulation at r = 1.5: -3.142
circulation at r = 3: -3.142
```

## Check

The other mechanism: a bar of length 0.2 m slides on rails at 3 m/s in 0.5 T. The force per charge, and the change of the area, give the same voltage.

```ndsharp
double length = 0.2, v = 3, b = 0.5;
double byForce = LineIntegral(p => Cross(V(v, 0), V(0, 0, b)), s => V(0, s), 0, length);
double Area(double time) => (1 + v * time) * length;
double byFlux = -b * (Area(0.1) - Area(0)) / 0.1;
Console.WriteLine($"v x B along the bar {byForce:0.000} V, -dPhi/dt {byFlux:0.000} V");
Check(Math.Abs(byForce - byFlux) < 1e-9, "motional emf");
```

```text
v x B along the bar -0.300 V, -dPhi/dt -0.300 V
```

### Answer

Two mechanisms that give the same number. A moving conductor: the magnetic force on its charges. A changing field: a new electric field whose circulation is not zero. Which is which depends on the observer, and that observation led to relativity.

## Limits

The flux rule can mislead when the path of the current jumps from one conductor to another (sliding contacts on a disc): then use the force law directly.

## Exercises

1. Induced $E$ at 0.5 m from the axis for $dB/dt = 2$ T/s, inside.
2. Why has a transformer no moving parts?

### Solutions

1. $r/2\cdot dB/dt = 0.5$ V/m.
2. The primary's alternating current changes the flux, which is enough.

## Summary

- $\nabla\times\vec E=-\partial_t\vec B$.
- Induced electric fields are not gradients: voltage depends on the path.
