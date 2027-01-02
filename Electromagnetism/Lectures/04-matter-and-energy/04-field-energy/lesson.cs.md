# 4.4 Energy stored in the fields

**Question.** A charged capacitor and a coil with current hold energy. Where is it?

**You need:** 2.4, 2.8, 3.4. **You get:** the energy densities of the two fields.

## The idea

The energy can be counted in the fields themselves, per unit volume:

$$u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0} \tag{1}$$

Integrated over space it gives the familiar $CV^2/2$ of a capacitor and $LI^2/2$ of a coil.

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

A coaxial cable, inner radius 1 mm, outer 3 mm, carrying 1 A and held at 10 V: energy per metre in each shell of radius $r$. Both fall as $1/r$. The electric energy is much smaller here, so it is drawn twenty times larger.

```ndsharp
double a = 1e-3, b = 3e-3, volts = 10, current = 1;
double EAt(double r) => volts / (r * Math.Log(b / a));
double BAt(double r) => Mu0 * current / (2 * Math.PI * r);
var radius = Linspace(a, b, 101);
NewFigure(8, 4);
Plot(radius.Select(r => r * 1000).ToArray(), radius.Select(r => Eps0 * EAt(r) * EAt(r) / 2 * 2 * Math.PI * r * 1e6 * 20).ToArray(), "#2a78d6", 2, label: "electric x 20");
Plot(radius.Select(r => r * 1000).ToArray(), radius.Select(r => BAt(r) * BAt(r) / (2 * Mu0) * 2 * Math.PI * r * 1e6).ToArray(), "#eb6834", 2, label: "magnetic");
XLabel("radius (mm)"); YLabel("uJ per metre of cable and of radius"); YLim(0, 120); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Add the shells. Then compare with $C'V^2/2$ and $L'I^2/2$, where per metre $C' = 2\pi\varepsilon_0/\ln(b/a)$ and $L' = \mu_0\ln(b/a)/2\pi$.

```ndsharp
int n = 10000;
double h = (b - a) / n, electric = 0, magnetic = 0;
for (int i = 0; i < n; i++)
{
    double r = a + (i + 0.5) * h;
    electric += Eps0 * EAt(r) * EAt(r) / 2 * 2 * Math.PI * r * h;
    magnetic += BAt(r) * BAt(r) / (2 * Mu0) * 2 * Math.PI * r * h;
}
double capacitance = 2 * Math.PI * Eps0 / Math.Log(b / a), inductance = Mu0 * Math.Log(b / a) / (2 * Math.PI);
Console.WriteLine($"electric: fields {electric * 1e9:0.0000} nJ/m, C V^2 / 2 = {capacitance * volts * volts / 2 * 1e9:0.0000} nJ/m");
Console.WriteLine($"magnetic: fields {magnetic * 1e9:0.0000} nJ/m, L I^2 / 2 = {inductance * current * current / 2 * 1e9:0.0000} nJ/m");
```

```text
electric: fields 2.5319 nJ/m, C V^2 / 2 = 2.5319 nJ/m
magnetic: fields 109.8612 nJ/m, L I^2 / 2 = 109.8612 nJ/m
```

## Check

The two ways of counting agree.

```ndsharp
Check(Math.Abs(electric / (capacitance * 50) - 1) < 1e-6 && Math.Abs(magnetic / (inductance / 2) - 1) < 1e-6, "field energy");
Console.WriteLine("both agree");
```

```text
both agree
```

### Answer

In the space where the fields are, with density (1). Counting it there gives the same totals as the circuit formulas, and it keeps making sense for waves, where there is no capacitor to hold it.

## Limits

Inside materials part of the energy goes into polarising them, and the formulas use $\vec D$ and $\vec H$. The energy of a point charge counted this way is infinite.

## Exercises

1. Energy density of a 1 T field?
2. And of $3\times10^6$ V/m, where air breaks down?

### Solutions

1. $1/2\mu_0 \approx 398$ kJ/m³.
2. $\approx 40$ J/m³: magnetic storage is far denser.

## Summary

- $u=\varepsilon_0E^2/2+B^2/2\mu_0$.
- Its integral is $CV^2/2$, $LI^2/2$.
