# 3.5 Maxwell's term: the displacement current

**Question.** Ampère's law round the wire of a charging capacitor gives two answers. Which is right?

**You need:** 2.4, 2.8, 3.1. **You get:** the Ampère-Maxwell law.

## The idea

A loop round the wire can be spanned by a flat disc, crossed by the current $I$, or by a bag that passes **between the plates**, crossed by no current. Ampère's law cannot give both. Maxwell added a term:

$$\oint_C\vec B\cdot d\vec l = \mu_0 I + \mu_0\varepsilon_0\frac{d}{dt}\int_S\vec E\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

Between the plates $E=Q/\varepsilon_0A$, so $\varepsilon_0\,d(EA)/dt = dQ/dt = I$: the **displacement current** equals the current in the wire. Taking the divergence of the local form gives the continuity equation (3.1).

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

Round plates of radius 10 cm charged with a current of 1 A: $B$ at the distance $r$ from the axis, between the plates.

```ndsharp
double current = 1, R = 0.1;
var r = Linspace(0.001, 0.3, 150);
double Field(double s) => s < R ? Mu0 * current * s / (2 * Math.PI * R * R) : Mu0 * current / (2 * Math.PI * s);
NewFigure(8, 4);
Plot(r.Select(s => s * 100).ToArray(), r.Select(s => Field(s) * 1e6).ToArray(), "#2a78d6", 2, label: "between the plates");
Plot(r.Select(s => s * 100).ToArray(), r.Select(s => Mu0 * current / (2 * Math.PI * s) * 1e6).ToArray(), "#eb6834", 1.5, "--", "round the wire");
XLabel("distance from the axis (cm)"); YLabel("B (uT)"); YLim(0, 8); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The capacitor charges through a resistor: $Q(t)=Q_0(1-e^{-t/\tau})$, here $Q_0 = 1\,\mu$C and $\tau = 1\,\mu$s. The current in the wire and $\varepsilon_0 A\,dE/dt$ between the plates:

```ndsharp
double q0 = 1e-6, tau = 1e-6, A = Math.PI * R * R, dt = 1e-10;
double Q(double t) => q0 * (1 - Math.Exp(-t / tau));
double EField(double t) => Q(t) / (Eps0 * A);
foreach (var t in new[] { 0.5e-6, 1e-6, 2e-6 })
{
    double wire = q0 / tau * Math.Exp(-t / tau), displacement = Eps0 * A * (EField(t + dt) - EField(t - dt)) / (2 * dt);
    Console.WriteLine($"t = {t * 1e6} us: wire {wire:0.000000} A, between the plates {displacement:0.000000} A");
    Check(Math.Abs(wire - displacement) < 1e-6, "displacement current");
}
```

```text
t = 0.5 us: wire 0.606531 A, between the plates 0.606531 A
t = 1 us: wire 0.367879 A, between the plates 0.367879 A
t = 2 us: wire 0.135335 A, between the plates 0.135335 A
```

## Check

The two surfaces on the same loop of radius 15 cm: one crosses the wire, one crosses all the electric flux.

```ndsharp
double now = 1e-6;
double disc = Mu0 * q0 / tau * Math.Exp(-now / tau);
double bag = Mu0 * Eps0 * Flux(p => V(0, 0, (EField(now + dt) - EField(now - dt)) / (2 * dt)), (u, v) => V(u * Math.Cos(v), u * Math.Sin(v)), 0, R, 0, 2 * Math.PI, 200);
Console.WriteLine($"mu0 I = {disc * 1e9:0.000} nT m, through the gap = {bag * 1e9:0.000} nT m");
Check(Math.Abs(bag / disc - 1) < 1e-4, "the two surfaces agree");
```

```text
mu0 I = 462.291 nT m, through the gap = 462.272 nT m
```

### Answer

Both, once the changing electric flux is counted: through the disc it is the current, through the bag the displacement current, and they are equal. "Ampère–Maxwell" and "Maxwell–Ampère" are this one law. A changing $\vec E$ makes $\vec B$ as a changing $\vec B$ makes $\vec E$, and that gives waves (part 5).

## Limits

The formulas ignore the fringing field at the edge of the plates. The displacement "current" moves no charge.

## Exercises

1. $B$ at the edge of the plates for 1 A?
2. At high frequency, does current "pass through" a capacitor?

### Solutions

1. $\mu_0/2\pi\cdot 0.1 = 2\ \mu$T.
2. No charge crosses the gap, but the displacement current carries the circuit on.

## Summary

- Ampère–Maxwell: currents and changing electric fields make $\vec B$.
- It is what makes charge conservation consistent.
