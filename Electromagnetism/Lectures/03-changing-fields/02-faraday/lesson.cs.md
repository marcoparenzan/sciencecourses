# 3.2 Faraday's law of induction

**Question.** A magnet passes through a coil. What voltage appears, and why?

**You need:** 1.3, 2.7. **You get:** the induced electromotive force as the rate of change of flux.

## The idea

The **electromotive force** round a loop equals minus the rate of change of the magnetic flux through it:

$$\mathcal E = -\frac{d\Phi_B}{dt},\qquad\Phi_B=\int_S\vec B\cdot d\vec A \tag{1}$$

With $N$ turns, $\mathcal E = -N\,d\Phi/dt$. It does not matter **why** the flux changes: the field changes, the loop moves or turns. The minus sign is Lenz's rule: the induced current opposes the change.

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

A small magnet (dipole moment $m = 1$ A m²) moves along the axis of a loop of radius 5 cm at 1 m/s. On the axis the flux through the loop is $\Phi = \mu_0 m R^2/2(R^2+z^2)^{3/2}$.

```ndsharp
static double Phi(double z) => Mu0 * 1 * 0.05 * 0.05 / (2 * Math.Pow(0.05 * 0.05 + z * z, 1.5));
double speed = 1, dt = 1e-5;
var t = Linspace(-0.25, 0.25, 501);
var emf = t.Select(s => -(Phi(speed * (s + dt)) - Phi(speed * (s - dt))) / (2 * dt)).ToArray();
NewFigure(8, 6);
Subplot(2, 1, 1); Plot(t, t.Select(s => Phi(speed * s) * 1e6).ToArray(), "#2a78d6", 2); Title("flux through the loop (uWb)");
Subplot(2, 1, 2); Plot(t, emf.Select(v => v * 1e3).ToArray(), "#eb6834", 2); Title("emf in one turn (mV)"); XLabel("time (s)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The peak voltage of a 100 turn coil at two speeds, and the sum of the voltage over the whole pass.

```ndsharp
foreach (var v in new[] { 1.0, 2 })
{
    var e = t.Select(s => -100 * (Phi(v * (s + dt)) - Phi(v * (s - dt))) / (2 * dt)).ToArray();
    Console.WriteLine($"{v} m/s: peak {e.Max() * 1e3:0.0} mV");
}
double integral = emf.Sum() * (t[1] - t[0]);
Console.WriteLine($"integral of the emf over the pass: {Math.Abs(integral) * 1e9:0.0} nV s");
```

```text
1 m/s: peak 21.6 mV
2 m/s: peak 43.1 mV
integral of the emf over the pass: 0.0 nV s
```

## Check

The flux formula against the sum of the dipole field over the disc, at $z = 3$ cm.

```ndsharp
V3<double> Dipole(V3<double> p)
{
    var d = p - V(0, 0, 0.03);
    double r = d.Norm;
    var n = (1 / r) * d;
    return (Mu0 / (4 * Math.PI * r * r * r)) * (3 * n.Z * n - V(0, 0, 1));
}
double flux = Flux(Dipole, (u, v) => V(u * Math.Cos(v), u * Math.Sin(v)), 0, 0.05, 0, 2 * Math.PI, 100);
Console.WriteLine($"sum over the disc {flux * 1e6:0.000} uWb, formula {Phi(0.03) * 1e6:0.000} uWb");
Check(Math.Abs(flux / Phi(0.03) - 1) < 1e-3, "flux of a dipole");
```

```text
sum over the disc 7.922 uWb, formula 7.923 uWb
```

### Answer

A pulse up and a pulse down: while the magnet approaches the flux grows, while it leaves the flux falls, and the voltage has opposite signs. Twice the speed gives twice the voltage for half the time; the integral over the pass is zero because the flux starts and ends at zero.

## Limits

The magnet is treated as a point dipole, good when it is much smaller than the coil. The current induced in a closed coil also brakes the magnet (3.4), ignored here.

## Exercises

1. A 10 cm² loop in a field that grows by 0.5 T in 10 ms. Voltage?
2. A loop moves in a uniform field without turning. Voltage?

### Solutions

1. $10^{-3}\cdot 0.5/0.01 = 50$ mV.
2. Zero: the flux does not change.

## Summary

- $\mathcal E=-N\,d\Phi/dt$.
- Only the change of flux matters.
