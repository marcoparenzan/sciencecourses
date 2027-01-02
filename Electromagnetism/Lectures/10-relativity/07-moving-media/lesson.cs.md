# 10.7 Electrodynamics of moving matter

**Question.** Does light go faster through water that flows with it?

**You need:** 10.6, 4.1. **You get:** Minkowski's relations, Fresnel's drag and the field in a moving insulator.

## The idea

$\vec D=\varepsilon\vec E$ and $\vec B=\mu\vec H$ hold where the matter is at rest. Transforming back to the laboratory gives Minkowski's relations:

$$\vec D+\frac{\vec v\times\vec H}{c^2}=\varepsilon(\vec E+\vec v\times\vec B), \qquad \vec B-\frac{\vec v\times\vec E}{c^2}=\mu(\vec H-\vec v\times\vec D) \tag{1}$$

A wave along the motion travels at the relativistic sum of $c/n$ and $v$:

$$u=\frac{c/n+v}{1+v/(nc)}\simeq\frac cn+v\Big(1-\frac1{n^2}\Big) \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MovingMedia.Fields(E, B, v, εr, μr)` returns $D$ and $H$; `LightSpeed(n, v)` is (2), `DragCoefficient`, `WilsonField` and `Current` (Ohm in a moving conductor).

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

## Fizeau

Water, $n=1.33$, flowing at 5 m/s.

```ndsharp
double n = 1.33, v = 5.0;
double with = MovingMedia.LightSpeed(n, v), against = MovingMedia.LightSpeed(n, -v);
Console.WriteLine($"with the water minus against it: {with - against:0.000} m/s");
Console.WriteLine($"2 v (1 - 1/n^2) = {2 * v * MovingMedia.DragCoefficient(n):0.000} m/s, not 2 v = {2 * v:0.000} m/s");
Check(Math.Abs(with - against - 2 * v * MovingMedia.DragCoefficient(n)) < 1e-6, "Fresnel's drag");
```

```text
with the water minus against it: 4.347 m/s
2 v (1 - 1/n^2) = 4.347 m/s, not 2 v = 10.000 m/s
```

## The same from Maxwell

A fast medium, $0.5c$. With $E$ along $y$ and $B=E/u$ along $z$, Maxwell without sources asks $H=uD$: Minkowski gives $D$ and $H$, and it holds for this $u$.

```ndsharp
double fast = 0.5 * C0, u = MovingMedia.LightSpeed(1.5, fast);
var (D, H) = MovingMedia.Fields(V(0, 1), V(0, 0, 1 / u), V(fast, 0), 2.25, 1.0);
Console.WriteLine($"u = {u / C0:0.0000} c");
Console.WriteLine($"H_z = {H.Z:E6},  u D_y = {u * D.Y:E6}");
Check(Math.Abs(H.Z / (u * D.Y) - 1) < 1e-9, "a wave of the moving medium");
```

```text
u = 0.8750 c
H_z = 3.981628E-003,  u D_y = 3.981628E-003
```

## The picture

The speed of light along a moving medium, for three indices.

```ndsharp
var beta = Linspace(-0.99, 0.99, 200);
NewFigure(8, 4);
foreach (var (index, color) in new[] { (1.0, "#8c8c8c"), (1.33, "#2a78d6"), (2.4, "#eb6834") })
    Plot(beta, beta.Select(b => MovingMedia.LightSpeed(index, b * C0) / C0).ToArray(), color, 2, label: $"n = {index}");
XLabel("speed of the medium / c"); YLabel("speed of light / c"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-010-1.png)

## A moving insulator

A slab crossing a field at 30 m/s in 0.5 T (example values).

```ndsharp
foreach (var (er, mr) in new[] { (1.0, 1.0), (5.0, 1.0), (5.0, 3.0) })
    Console.WriteLine($"eps_r = {er}, mu_r = {mr}: E = {MovingMedia.WilsonField(30.0, 0.5, er, mr):0.000} V/m (a conductor: {30 * 0.5:0.000})");
```

```text
eps_r = 1, mu_r = 1: E = 0.000 V/m (a conductor: 15.000)
eps_r = 5, mu_r = 1: E = 12.000 V/m (a conductor: 15.000)
eps_r = 5, mu_r = 3: E = 14.000 V/m (a conductor: 15.000)
```

### Answer

Yes, but only by the fraction $1-1/n^2$ of the speed of the water. Fizeau measured it before relativity explained it.

## Limits

Uniform motion, linear matter without dispersion. Rotating bodies need care with the non inertial frame; in a dispersive medium (2) gets a further term.

## Exercises

1. What is the drag coefficient of vacuum?
2. In which limit does an insulator behave like a moving conductor?

### Solutions

1. Zero: the vacuum has no rest frame.
2. $\varepsilon_r\to\infty$.

## Summary

- Constitutive laws hold in the rest frame of the matter.
- $u=(c/n+v)/(1+v/nc)$: partial drag.
- A moving insulator has $E=vB(1-1/\varepsilon_r\mu_r)$.
