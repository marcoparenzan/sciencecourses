# 7.1 Charge is conserved: the continuity equation

**Question.** Charge is neither created nor destroyed. How is that written for each point of space?

**You need:** 1.4. **You get:** the continuity equation and Kirchhoff's current law as its special case.

## The idea

$\rho$ is the charge per unit volume, $\vec J$ the current per unit area. The charge inside a volume changes only by what flows through its surface:

$$\frac{d}{dt}\int_V\rho\,dV = -\oint_{\partial V}\vec J\cdot d\vec A\qquad\Longleftrightarrow\qquad\frac{\partial\rho}{\partial t}+\nabla\cdot\vec J=0 \tag{1}$$

This is **local** conservation: charge cannot vanish here and appear far away, it must travel. At a node of a circuit, where no charge piles up, (1) says that the currents sum to zero: Kirchhoff's current law.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.Continuity(rho, J, p, t, dx, dt)` is the left side of (1) at a point; it is zero when charge is conserved.

```ndsharp
using MathemaSharp.Geometry;
using MathemaSharp.Electromagnetics;

// Short names for what every lesson uses. The equations themselves are in MathemaSharp.Electromagnetics.
static readonly double C0 = EmConstants<double>.C, Eps0 = EmConstants<double>.Epsilon0, Mu0 = EmConstants<double>.Mu0;
static readonly double Qe = EmConstants<double>.ElementaryCharge, Me = EmConstants<double>.ElectronMass, Mp = EmConstants<double>.ProtonMass;
static readonly double K = EmConstants<double>.Coulomb;
static Vector3<double> V(double x, double y, double z = 0) => new(x, y, z);
static double Dot(Vector3<double> a, Vector3<double> b) => Vector3<double>.Dot(a, b);
static Vector3<double> Cross(Vector3<double> a, Vector3<double> b) => Vector3<double>.Cross(a, b);

// Drawing. Arrows of the same length on a grid of the plane z = 0: the direction of the field.
void Arrows(Func<Vector3<double>, Vector3<double>> F, double half, int count = 13, string color = "#8c8c8c")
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
void FieldLine(Func<Vector3<double>, Vector3<double>> F, double x, double y, double half, string color = "#2a78d6", double sense = 1)
{
    var line = FieldLines.Trace(F, x, y, half, sense * half / 150);
    Plot(line.X, line.Y, color, 1.2);
}
void Dot2(double x, double y, string color = "#eb6834") => Polygon(
    Linspace(0, 2 * Math.PI, 25).Select(t => x + 0.07 * Math.Cos(t)).ToArray(),
    Linspace(0, 2 * Math.PI, 25).Select(t => y + 0.07 * Math.Sin(t)).ToArray(), color, 1);
void Frame(double half) { XLim(-half, half); YLim(-half, half); AxisEqual(); }
```

## The picture

A made-up cloud of charge on a line, moving to the right at 1 m/s and spreading: $\rho$ at three times.

```ndsharp
static double Rho(double x, double t) { double w = 0.5 + 0.2 * t; return Math.Exp(-Math.Pow((x - t) / w, 2)) / (w * Math.Sqrt(Math.PI)); }
static double J(double x, double t) => Rho(x, t) * (1 + 0.2 * (x - t) / (0.5 + 0.2 * t));
var x = Linspace(-2, 6, 321);
NewFigure(8, 4);
string[] colors = ["#2a78d6", "#eb6834", "#1b9e5a"];
for (int k = 0; k < 3; k++) Plot(x, x.Select(v => Rho(v, 1.5 * k)).ToArray(), colors[k], 2, label: $"t = {1.5 * k} s");
XLabel("x (m)"); YLabel("charge per metre"); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The total charge stays 1 C.

```ndsharp
static double Charge1D(double from, double to, double t) =>
    VectorCalculus.VolumeIntegral(p => Rho(p.X, t), V(from, 0, 0), V(to, 1, 1), 200) ;
foreach (var t in new[] { 0.0, 1.5, 3 }) Console.WriteLine($"t = {t} s: total {Charge1D(-8, 12, t):0.000000} C");
```

```text
t = 0 s: total 1.000000 C
t = 1.5 s: total 1.000000 C
t = 3 s: total 1.000000 C
```

## Check

Between $x=0$ and $x=2$: the rate of change of the charge equals what enters at 0 minus what leaves at 2. And (1) holds at a point.

```ndsharp
double t0 = 1, h = 1e-4;
double rate = (Charge1D(0, 2, t0 + h) - Charge1D(0, 2, t0 - h)) / (2 * h);
double net = J(0, t0) - J(2, t0);
double local = Maxwell.Continuity((p, t) => Rho(p.X, t), (p, t) => V(J(p.X, t), 0), V(1.3, 0), t0, h, h);
Console.WriteLine($"rate of change {rate:0.0000}, in minus out {net:0.0000}");
Console.WriteLine($"drho/dt + dJ/dx at x = 1.3: {Math.Abs(local):0.00000}");
Check(Math.Abs(rate - net) < 1e-3 && Math.Abs(local) < 1e-5, "continuity");
```

```text
rate of change -0.0598, in minus out -0.0598
drho/dt + dJ/dx at x = 1.3: 0.00000
```

### Answer

$\partial_t\rho + \nabla\cdot\vec J = 0$: where current flows out of a point, the charge there falls. It is not one of Maxwell's four equations, because it follows from them (7.2).

## Limits

$\rho$ and $\vec J$ are averages over many carriers. At the scale of single electrons they are sums of points.

## Exercises

1. Three wires meet at a node: 2 A and 3 A come in. What leaves by the third?
2. A steady current flows. What is $\nabla\cdot\vec J$?

### Solutions

1. 5 A.
2. Zero, since nothing changes in time.

## Summary

- $\partial_t\rho+\nabla\cdot\vec J=0$.
- Without accumulation: Kirchhoff's current law.
