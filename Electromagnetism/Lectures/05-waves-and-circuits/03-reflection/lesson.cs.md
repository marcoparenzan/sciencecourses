# 5.3 Reflection at an interface

**Question.** How much of a wave is reflected where the material changes?

**You need:** 4.6, 5.1. **You get:** the Fresnel coefficients at normal incidence, seen in a simulation.

## The idea

In a material with $\varepsilon_r$ the speed is $c/n$, $n=\sqrt{\varepsilon_r}$, and $B = nE/c$. At an interface the tangential $E$ and $H$ are continuous (4.6). For an incident amplitude 1, reflected $r$, transmitted $t$: $1+r=t$ and $n_1(1-r) = n_2t$, hence

$$r = \frac{n_1-n_2}{n_1+n_2},\qquad t = \frac{2n_1}{n_1+n_2} \tag{1}$$

The power fractions are $R=r^2$ and $T=(n_2/n_1)\,t^2$, with $R+T=1$.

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

A pulse meets, at cell 400, a material with $\varepsilon_r = 4$ ($n=2$).

```ndsharp
// Ey and c Bz on two grids half a cell apart, stepped in turn (the Yee scheme). c = 1, dx = 1, dt = courant.
static (double[] E, double[] H) Wave(double[] eps, double courant, int steps, double centre, double width)
{
    int n = eps.Length;
    var e = new double[n];
    var h = new double[n];
    for (int i = 0; i < n; i++)
    {
        e[i] = Math.Exp(-Math.Pow((i - centre) / width, 2));
        // the magnetic field half a step later and half a cell further: a pulse moving to the right
        h[i] = Math.Exp(-Math.Pow((i + 0.5 - centre - courant / 2) / width, 2)) * Math.Sqrt(eps[i]);
    }
    for (int s = 0; s < steps; s++)
    {
        for (int i = 1; i < n; i++) e[i] -= courant / eps[i] * (h[i] - h[i - 1]);
        for (int i = 0; i < n - 1; i++) h[i] -= courant * (e[i + 1] - e[i]);
    }
    return (e, h);
}
var eps = Enumerable.Range(0, 800).Select(i => i < 400 ? 1.0 : 4.0).ToArray();
var x = Linspace(0, 799, 800);
var before = Wave(eps, 0.5, 200, 200, 30).E;
var after = Wave(eps, 0.5, 800, 200, 30).E;
NewFigure(9, 4);
Plot(x, before, "#8c8c8c", 2, label: "before");
Plot(x, after, "#2a78d6", 2, label: "after");
Plot([400, 400], [-0.5, 1.1], "#eb6834", 2, "--", "interface");
XLabel("cell"); YLabel("E"); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The amplitudes of the two pulses after the interface, against (1).

```ndsharp
double reflected = after.Take(400).Min(), transmitted = after.Skip(400).Max();
Console.WriteLine($"reflected {reflected:0.000} (formula {(1.0 - 2) / 3:0.000}), transmitted {transmitted:0.000} (formula {2.0 / 3:0.000})");
```

```text
reflected -0.334 (formula -0.333), transmitted 0.666 (formula 0.667)
```

## Check

Energy: $R+T=1$. And glass, $n=1.5$, reflects four per cent per face.

```ndsharp
foreach (var n2 in new[] { 1.5, 2.0 })
{
    double r = (1 - n2) / (1 + n2), t = 2 / (1 + n2);
    Console.WriteLine($"n = {n2}: R = {r * r:0.000}, T = {n2 * t * t:0.000}");
    Check(Math.Abs(r * r + n2 * t * t - 1) < 1e-12, "R + T = 1");
}
Check(Math.Abs(reflected + 1.0 / 3) < 0.01 && Math.Abs(transmitted - 2.0 / 3) < 0.01, "simulation");
```

```text
n = 1.5: R = 0.040, T = 0.960
n = 2: R = 0.111, T = 0.889
```

### Answer

A fraction $\big((n_1-n_2)/(n_1+n_2)\big)^2$ of the power. Going into the denser material the reflected pulse is inverted, and the transmitted one is smaller and shorter, because it travels more slowly. The same formulas, with impedances, describe a cable with a wrong termination.

## Limits

Normal incidence only. At an angle the result depends on the polarisation, and beyond a critical angle all is reflected.

## Exercises

1. $r$ when $n_1 = n_2$?
2. $R$ from water ($n=1.33$) into air?

### Solutions

1. Zero: no interface.
2. $(0.33/2.33)^2 \approx 0.020$, the same in both directions.

## Summary

- $r=(n_1-n_2)/(n_1+n_2)$.
- Boundary conditions decide what crosses.
