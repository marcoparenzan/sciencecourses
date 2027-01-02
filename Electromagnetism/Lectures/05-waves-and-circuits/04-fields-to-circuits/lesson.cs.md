# 5.4 From fields to circuits

**Question.** Circuit theory never mentions E and B. When is that allowed?

**You need:** 3.1, 3.3, 4.4, 4.5. **You get:** the condition for lumped circuits, and the impedance of a cable.

## The idea

Kirchhoff's laws are Maxwell's equations with two assumptions:

- **KCL** is continuity (3.1) with no charge piling up at the nodes;
- **KVL** is $\oint\vec E\cdot d\vec l = 0$, true if no changing flux crosses the loops of the circuit;

and the changing fields are kept **inside** the components: $\vec E$ in capacitors, $\vec B$ in inductors. All this needs the circuit to be much smaller than the wavelength, $\lambda = c/f$. A useful rule: size below $\lambda/10$.

Beyond it, a cable has capacitance and inductance per metre, and behaves as a **transmission line** with

$$Z_0 = \sqrt{L'/C'},\qquad v = 1/\sqrt{L'C'} \tag{1}$$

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

The largest size that can be treated as lumped, against the frequency.

```ndsharp
var decades = Linspace(1, 10, 91);
NewFigure(8, 4);
Plot(decades, decades.Select(d => Math.Log10(C0 / Math.Pow(10, d) / 10)).ToArray(), "#2a78d6", 2);
XLabel("log10 of the frequency (Hz)"); YLabel("log10 of lambda / 10 (m)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The phase difference between the ends of 10 cm of wire.

```ndsharp
foreach (var f in new[] { 50.0, 1e6, 100e6, 2.4e9 })
    Console.WriteLine($"f = {f,10:G3} Hz: lambda = {C0 / f,10:G3} m, phase along 10 cm = {360 * 0.1 * f / C0,8:0.000} degrees");
```

```text
f =         50 Hz: lambda =      6E+06 m, phase along 10 cm =    0.000 degrees
f =      1E+06 Hz: lambda =        300 m, phase along 10 cm =    0.120 degrees
f =      1E+08 Hz: lambda =          3 m, phase along 10 cm =   12.008 degrees
f =    2.4E+09 Hz: lambda =      0.125 m, phase along 10 cm =  288.199 degrees
```

## Check

The coaxial cable of 4.4 in air, outer over inner radius $b/a = 3$.

```ndsharp
double cap = 2 * Math.PI * Eps0 / Math.Log(3), ind = Mu0 * Math.Log(3) / (2 * Math.PI);
Console.WriteLine($"C' = {cap * 1e12:0.00} pF/m, L' = {ind * 1e9:0.00} nH/m");
Console.WriteLine($"Z0 = {Math.Sqrt(ind / cap):0.00} ohm, v = {1 / Math.Sqrt(ind * cap) / C0:0.000000} c");
Check(Math.Abs(Math.Sqrt(ind / cap) - 59.96 * Math.Log(3)) < 0.05, "Z0");
```

```text
C' = 50.64 pF/m, L' = 219.72 nH/m
Z0 = 65.87 ohm, v = 1.000000 c
```

### Answer

When the circuit is small compared with the wavelength: then every part sees the same instant, and voltages and currents are enough. At mains frequency the wavelength is 6000 km, so a building is small; at 2.4 GHz a few centimetres already need the fields, or at least the transmission line. The signal in a cable travels at the speed of light of its insulator: it is the field that moves.

## Limits

The $\lambda/10$ rule is a convention; what is acceptable depends on the accuracy wanted. Real circuits also radiate and couple through stray capacitance and inductance.

## Exercises

1. Is a 30 cm board lumped at 1 MHz? At 1 GHz?
2. What changes in the coax if it is filled with $\varepsilon_r = 2.25$?

### Solutions

1. Yes ($\lambda = 300$ m); no ($\lambda = 30$ cm).
2. $C'$ grows by 2.25, $Z_0$ and $v$ fall by 1.5.

## Summary

- Circuit laws are the slow limit of Maxwell's equations.
- Size below $\lambda/10$, otherwise think of waves.
