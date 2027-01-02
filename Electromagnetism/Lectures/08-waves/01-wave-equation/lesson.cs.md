# 8.1 From the equations to waves

**Question.** Why do Maxwell's equations give waves, and how fast are they?

**You need:** 7.3. **You get:** the wave equation, and a simulation of it.

## The idea

For fields that depend only on $x$, with $\vec E = E_y\hat y$ and $\vec B = B_z\hat z$, the two curl equations read

$$\frac{\partial E_y}{\partial x} = -\frac{\partial B_z}{\partial t},\qquad\frac{\partial B_z}{\partial x} = -\mu_0\varepsilon_0\frac{\partial E_y}{\partial t} \tag{1}$$

Differentiate the first in $x$, use the second:

$$\frac{\partial^2E_y}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2E_y}{\partial t^2},\qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \tag{2}$$

Any shape $f(x-ct)$ solves it: it travels without changing. To simulate, (1) is stepped on two grids shifted by half a cell.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Yee(eps, courant, steps, centre, width)` is the simulation on the two grids; `Waves.Speed(mu, eps)` is $c$.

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

A pulse moving right, at three moments. Units with $c=1$, cells of size 1, half a cell of time per step.

```ndsharp
var vacuum = Full(400, 1);
double[] Pulse(int steps) => Waves.Yee(vacuum, 0.5, steps, 60.0, 12.0).E;
NewFigure(9, 4);
string[] colors = ["#2a78d6", "#eb6834", "#1b9e5a"];
for (int k = 0; k < 3; k++) Plot(Linspace(0, 399, 400), Pulse(200 * k), colors[k], 2, label: $"{200 * k} steps");
XLabel("cell"); YLabel("E"); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The position of the peak gives the speed: cells travelled over time.

```ndsharp
static int Peak(double[] v) => Array.IndexOf(v, v.Max());
int start = Peak(Pulse(0)), end = Peak(Pulse(400));
Console.WriteLine($"peak from {start} to {end}: speed {(end - start) / (400 * 0.5):0.000} c");
```

```text
peak from 60 to 260: speed 1.000 c
```

## Check

The number behind $c$, in several types: $1/\sqrt{\mu_0\varepsilon_0}$.

```ndsharp
static void Speed<T>() where T : IFloatingPointIeee754<T> =>
    Console.WriteLine($"{typeof(T).Name,-9} c = {double.CreateChecked(Waves.Speed(EmConstants<T>.Mu0, EmConstants<T>.Epsilon0)):0} m/s");
Speed<float>(); Speed<double>(); Speed<Decimal32>(); Speed<Decimal64>();
Check(Math.Abs(Waves.Speed(Mu0, Eps0) - C0) < 1, "speed of light");
```

```text
Single    c = 299792480 m/s
Double    c = 299792458 m/s
Decimal32 c = 299792500 m/s
Decimal64 c = 299792458 m/s
```

### Answer

A changing $\vec B$ makes a curling $\vec E$, a changing $\vec E$ a curling $\vec B$: the two feed each other and the disturbance moves on, at $1/\sqrt{\mu_0\varepsilon_0} = 299\,792\,458$ m/s. Light is this. The number has nine digits: a type that holds about seven, such as `float` or `Decimal32`, gets the last ones wrong.

## Limits

The grid is exact in one dimension only when $c\,dt = dx$; with $0.5$, as here, short wavelengths travel slightly slower than long ones (numerical dispersion).

## Exercises

1. What does $f(x+ct)$ describe?
2. What happens to the simulation if $c\,dt > dx$?

### Solutions

1. A wave moving towards $-x$.
2. It grows without bound: information cannot cross more than one cell per step.

## Summary

- The curl equations give the wave equation.
- $c=1/\sqrt{\mu_0\varepsilon_0}$.
