# 8.3 Reflection at an interface

**Question.** How much of a wave is reflected where the material changes?

**You need:** 4.2, 8.1. **You get:** the Fresnel coefficients at normal incidence, seen in a simulation.

## The idea

In a material with $\varepsilon_r$ the speed is $c/n$, $n=\sqrt{\varepsilon_r}$, and $B = nE/c$. At an interface the tangential $E$ and $H$ are continuous (4.2). For an incident amplitude 1, reflected $r$, transmitted $t$: $1+r=t$ and $n_1(1-r) = n_2t$, hence

$$r = \frac{n_1-n_2}{n_1+n_2},\qquad t = \frac{2n_1}{n_1+n_2} \tag{1}$$

The power fractions are $R=r^2$ and $T=(n_2/n_1)\,t^2$, with $R+T=1$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Yee` runs the pulse through the two materials; `Waves.Fresnel(0, n1, n2)` gives (1) at normal incidence.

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

A pulse meets, at cell 400, a material with $\varepsilon_r = 4$ ($n=2$).

```ndsharp
var eps = Enumerable.Range(0, 800).Select(i => i < 400 ? 1.0 : 4.0).ToArray();
var x = Linspace(0, 799, 800);
var before = Waves.Yee(eps, 0.5, 200, 200.0, 30.0).E;
var after = Waves.Yee(eps, 0.5, 800, 200.0, 30.0).E;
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
var exact = Waves.Fresnel(0, 1, 2);
double reflected = after.Take(400).Min(), transmitted = after.Skip(400).Max();
Console.WriteLine($"reflected {reflected:0.000} (formula {exact.Rs.Real:0.000}), transmitted {transmitted:0.000} (formula {exact.Ts.Real:0.000})");
```

```text
reflected -0.334 (formula -0.333), transmitted 0.666 (formula 0.667)
```

## Check

Energy: $R+T=1$. And glass, $n=1.5$, reflects four per cent per face.

```ndsharp
foreach (var n2 in new[] { 1.5, 2.0 })
{
    var f = Waves.Fresnel(0, 1, n2);
    double r = f.Rs.Real, t = f.Ts.Real;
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
