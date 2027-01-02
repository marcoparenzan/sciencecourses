# 1.7 The delta function and Helmholtz's theorem

**Question.** Gauss's law says the divergence of a point charge's field is zero everywhere except where the charge is. Where is the flux made? And do divergence and curl fix a field?

**You need:** 1.4, 1.5. **You get:** the delta function, and why Maxwell gives two equations for each field.

## The idea

Away from the origin $\nabla\cdot(\hat r/r^2)=0$, yet the flux through every sphere around it is $4\pi$. All of it is made at one point:

$$\nabla\cdot\frac{\hat r}{r^2} = 4\pi\,\delta^3(\vec r), \qquad \nabla^2\frac1r = -4\pi\,\delta^3(\vec r) \tag{1}$$

$\delta^3$ is zero outside the origin and has integral 1. It is a limit: smooth the potential over a length $a$, take the Laplacian, and let $a\to0$.

**Helmholtz**: a field that vanishes at infinity is fixed by its divergence and its curl, and splits into

$$\vec F = -\nabla\phi + \nabla\times\vec A \tag{2}$$

This is why Maxwell's theory has a divergence **and** a curl equation for $\vec E$, and again for $\vec B$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Fields.Softened(a)` is $1/\sqrt{r^2+a^2}$; `VectorCalculus.Laplacian`, `Divergence` and `Curl` are the operators.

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

$-\nabla^2$ of the smoothed potential, divided by $4\pi$: higher and narrower as $a$ shrinks.

```ndsharp
var r = Linspace(0, 1.5, 151);
double Spike(double a, double x) => -VectorCalculus.Laplacian(Fields.Softened(a), V(x, 0), 1e-4) / (4 * Math.PI);
NewFigure(8, 4);
string[] colors = ["#2a78d6", "#1b9e5a", "#eb6834"];
double[] widths = [0.5, 0.35, 0.25];
for (int k = 0; k < 3; k++) Plot(r, r.Select(x => Spike(widths[k], x)).ToArray(), colors[k], 2, label: $"a = {widths[k]}");
XLabel("r"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The integral over space of each spike: $\int 4\pi r^2\,(\dots)\,dr$.

```ndsharp
foreach (var a in widths)
{
    double total = 0, h = 20.0 / 4000;
    for (int i = 0; i < 4000; i++) { double x = (i + 0.5) * h; total += Spike(a, x) * 4 * Math.PI * x * x * h; }
    Console.WriteLine($"a = {a,4}: integral {total:0.000}");
    Check(Math.Abs(total - 1) < 0.002, "unit weight");
}
```

```text
a =  0.5: integral 0.999
a = 0.35: integral 1.000
a = 0.25: integral 1.000
```

## Check

$\vec F=(x-y,\,x+y,\,0)$ is the sum of a pure outflow (no curl) and a pure swirl (no divergence).

```ndsharp
var Out = Fields.Linear(V(1, 0), V(0, 1), V(0, 0));
var Swirl = Fields.Linear(V(0, -1), V(1, 0), V(0, 0));
var at = V(0.4, 0.7);
Console.WriteLine($"outflow: div {VectorCalculus.Divergence(Out, at):0.000}, curl z {Math.Abs(VectorCalculus.Curl(Out, at).Z):0.000}");
Console.WriteLine($"swirl:   div {Math.Abs(VectorCalculus.Divergence(Swirl, at)):0.000}, curl z {VectorCalculus.Curl(Swirl, at).Z:0.000}");
var sum = Fields.Add(Out, Swirl)(at);
Console.WriteLine($"sum at (0.4, 0.7) = ({sum.X:0.000}, {sum.Y:0.000})");
```

```text
outflow: div 2.000, curl z 0.000
swirl:   div 0.000, curl z 2.000
sum at (0.4, 0.7) = (-0.300, 1.100)
```

### Answer

At the point: the divergence of a point charge's field is a delta function of weight $q/\varepsilon_0$. And yes: with the field vanishing far away, divergence and curl fix it.

## Limits

The delta function means something only inside an integral. The two linear fields of the check do not vanish at infinity: their split is not unique, and it is shown only as an example of (2).

## Exercises

1. $\int f(x)\,\delta(x-2)\,dx=?$
2. A field has zero divergence and zero curl everywhere and vanishes at infinity. Which field?

### Solutions

1. $f(2)$.
2. The zero field.

## Summary

- $\nabla\cdot(\hat r/r^2)=4\pi\delta^3(\vec r)$: a point source.
- Divergence and curl together determine a field.
