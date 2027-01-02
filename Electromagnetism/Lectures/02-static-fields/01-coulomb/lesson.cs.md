# 2.1 Coulomb's law

**Question.** Two charges push or pull each other. By how much, and how does it compare with gravity?

**You need:** 1.1. **You get:** the inverse square law and the size of the electric force.

## The idea

Two point charges at rest, a distance $r$ apart:

$$\vec F = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1q_2}{r^2}\,\hat r \tag{1}$$

Like charges repel, unlike charges attract. $\varepsilon_0 = 8.854\times10^{-12}$ F/m, so $K = 1/4\pi\varepsilon_0 \approx 8.99\times10^9$ N m²/C². The force on charge 2 is $q_2\vec E$, where $\vec E = Kq_1\hat r/r^2$ is the field of charge 1.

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

Two charges of $1\,\mu$C: the force against the distance.

```ndsharp
var r = Linspace(0.05, 0.5, 91);
NewFigure(7, 4);
Plot(r, r.Select(d => K * 1e-12 / (d * d)).ToArray(), "#2a78d6", 2);
XLabel("distance (m)"); YLabel("force (N)"); Title("1 uC and 1 uC");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Doubling the distance divides the force by four.

```ndsharp
foreach (var d in new[] { 0.1, 0.2, 0.4 })
    Console.WriteLine($"r = {d} m: F = {K * 1e-12 / (d * d):0.0000} N");
```

```text
r = 0.1 m: F = 0.8988 N
r = 0.2 m: F = 0.2247 N
r = 0.4 m: F = 0.0562 N
```

## Check

Electron and proton: the electric force over the gravitational one, $\dfrac{Ke^2}{G m_e m_p}$. The distance cancels. The denominator is about $10^{-67}$: not every number type can hold it.

```ndsharp
static void Ratio<T>() where T : IFloatingPointIeee754<T>
{
    T k = T.CreateChecked(8.9875517923e9), e = T.CreateChecked(1.602176634e-19);
    T g = T.CreateChecked(6.6743e-11), me = T.CreateChecked(9.1093837015e-31), mp = T.CreateChecked(1.67262192369e-27);
    T electric = k * e * e, gravity = g * me * mp;
    Console.WriteLine($"{typeof(T).Name,-9} gravity term {double.CreateChecked(gravity):E2}, ratio {double.CreateChecked(electric / gravity):E4}");
}
Ratio<float>(); Ratio<double>(); Ratio<Decimal32>(); Ratio<Decimal64>();
double ratio = K * Math.Pow(1.602176634e-19, 2) / (6.6743e-11 * 9.1093837015e-31 * 1.67262192369e-27);
Check(ratio > 2.2e39 && ratio < 2.3e39, "about 2.27e39");
```

```text
Single    gravity term 0.00E+000, ratio Infinity
Double    gravity term 1.02E-067, ratio 2.2687E+039
Decimal32 gravity term 1.02E-067, ratio 2.2687E+039
Decimal64 gravity term 1.02E-067, ratio 2.2687E+039
```

### Answer

The force follows (1): it falls with the square of the distance. Between an electron and a proton it is about $2.3\times10^{39}$ times the gravitational force. We do not notice it because matter is almost exactly neutral. In `float` the gravitational term becomes zero: the choice of number type matters.

## Limits

(1) holds for charges **at rest**, small compared with their distance. Moving charges also make magnetic fields, and changes travel at the speed of light (part 5).

## Exercises

1. Force between $+2$ nC and $-2$ nC at 1 cm?
2. What distance halves the force of two charges 10 cm apart?

### Solutions

1. $K\cdot 4\times10^{-18}/10^{-4} \approx 3.6\times10^{-4}$ N, attractive.
2. $10\sqrt2 \approx 14.1$ cm.

## Summary

- $F = Kq_1q_2/r^2$, along the line joining the charges.
- The electric force dwarfs gravity; neutrality hides it.
