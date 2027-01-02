# 3.4 Lenz's rule and inductance

**Question.** A coil resists changes of its current. Where does that come from?

**You need:** 2.8, 3.2. **You get:** the inductance of a solenoid and the RL transient.

## The idea

The current of a coil makes a flux through the coil itself, proportional to the current: $N\Phi = LI$. By Faraday a changing current induces

$$\mathcal E = -L\,\frac{dI}{dt} \tag{1}$$

against the change (Lenz). $L$ is the **inductance**. For a long solenoid ($N$ turns, length $l$, section $A$), $B=\mu_0NI/l$ gives $L=\mu_0N^2A/l$. A source $V$ with a resistor and a coil obeys $V = RI + L\,dI/dt$, so

$$I(t) = \frac VR\left(1-e^{-t/\tau}\right),\qquad\tau = \frac LR \tag{2}$$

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

1000 turns, 20 cm long, 2 cm radius, in series with 10 Ω, connected to 5 V.

```ndsharp
double turns = 1000, len = 0.2, area = Math.PI * 0.02 * 0.02, R = 10, volts = 5;
double L = Mu0 * turns * turns * area / len, tau = L / R;
var t = Linspace(0, 5 * tau, 101);
NewFigure(8, 4);
Plot(t.Select(s => s * 1e3).ToArray(), t.Select(s => volts / R * (1 - Math.Exp(-s / tau))).ToArray(), "#2a78d6", 2, label: "current (A)");
Plot(t.Select(s => s * 1e3).ToArray(), t.Select(s => volts * Math.Exp(-s / tau) / 10).ToArray(), "#eb6834", 2, label: "coil voltage (V) / 10");
XLabel("time (ms)"); Legend("center right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The inductance and the time constant.

```ndsharp
Console.WriteLine($"L = {L * 1e3:0.000} mH, tau = {tau * 1e3:0.000} ms");
Console.WriteLine($"current after one tau: {volts / R * (1 - Math.Exp(-1)):0.0000} A of {volts / R} A");
```

```text
L = 7.896 mH, tau = 0.790 ms
current after one tau: 0.3161 A of 0.5 A
```

## Check

Solve $L\,dI/dt = V - RI$ step by step (the midpoint method) and compare with (2) at $t=\tau$.

```ndsharp
int n = 1000;
double h = tau / n, current = 0;
for (int i = 0; i < n; i++)
{
    double half = current + h / 2 * (volts - R * current) / L;
    current += h * (volts - R * half) / L;
}
Console.WriteLine($"stepped {current:0.000000} A, formula {volts / R * (1 - Math.Exp(-1)):0.000000} A");
Check(Math.Abs(current - volts / R * (1 - Math.Exp(-1))) < 1e-6, "RL transient");
```

```text
stepped 0.316060 A, formula 0.316060 A
```

### Answer

The coil's own changing flux induces a voltage against the change, $-L\,dI/dt$. At the first instant it equals the source and no current flows; then the current grows with time constant $L/R$. Interrupting the current quickly makes $dI/dt$ huge, and so the voltage.

## Limits

The long solenoid formula overestimates a short coil. An iron core multiplies $L$ but saturates.

## Exercises

1. How does $L$ change if the turns are doubled in the same length?
2. Why do relay coils carry a diode in parallel?

### Solutions

1. Four times.
2. It gives the current a path when the switch opens, avoiding a voltage spike.

## Summary

- $L = N\Phi/I$, $\mathcal E=-L\,dI/dt$.
- RL time constant $L/R$.
