# 4.2 At an interface: boundary conditions

**Question.** What happens to the fields where one material meets another?

**You need:** 1.4, 1.5, 2.3. **You get:** the four boundary conditions, checked with image charges.

## The idea

In materials use $\vec D = \varepsilon_0\varepsilon_r\vec E$ and $\vec H = \vec B/\mu_0\mu_r$. Apply the four laws to a flat box and a flat loop across the surface, with $\hat n$ from side 1 to side 2:

$$\hat n\cdot(\vec D_2-\vec D_1)=\rho_s,\quad\hat n\cdot(\vec B_2-\vec B_1)=0,\quad\hat n\times(\vec E_2-\vec E_1)=0,\quad\hat n\times(\vec H_2-\vec H_1)=\vec J_s \tag{1}$$

$\rho_s$ and $\vec J_s$ are the **free** surface charge and current. Between two insulators both are zero: tangential $E$ and normal $D$ are continuous, so field lines bend.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.ChargeAboveInterface(q, h, e1, e2)` is the exact field with its image charges, above and below.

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

A charge in air above a material with $\varepsilon_r = 4$. The exact field uses **image charges**: above, the charge plus an image below; below, a weakened charge at the original place.

```ndsharp
double e1 = 1, e2 = 4;
var E = Dielectrics.ChargeAboveInterface(1e-9, 1.0, e1, e2);
NewFigure(7, 7);
for (int k = 0; k < 16; k++) FieldLine(E, 0.08 * Math.Cos((k + 0.5) * Math.PI / 8), 1 + 0.08 * Math.Sin((k + 0.5) * Math.PI / 8), 3);
Plot([-3, 3], [0, 0], "#eb6834", 2);
Dot2(0, 1);
Text(-2.8, 0.15, "eps 1");
Text(-2.8, -0.35, "eps 4");
Frame(3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Just above and just below three points of the surface.

```ndsharp
foreach (var x in new[] { 0.5, 1.0, 2 })
{
    var up = E(V(x, 1e-12));
    var down = E(V(x, -1e-12));
    Console.WriteLine($"x = {x}: Et {up.X:0.0000} | {down.X:0.0000}   eps En {e1 * up.Y:0.0000} | {e2 * down.Y:0.0000}");
}
```

```text
x = 0.5: Et 1.2862 | 1.2862   eps En -10.2895 | -10.2895
x = 1: Et 1.2710 | 1.2710   eps En -5.0841 | -5.0841
x = 2: Et 0.6431 | 0.6431   eps En -1.2862 | -1.2862
```

## Check

The refraction of the field lines: $\tan\theta_2/\tan\theta_1 = \varepsilon_2/\varepsilon_1$, angles from the normal.

```ndsharp
var above = E(V(1, 1e-12));
var inside = E(V(1, -1e-12));
double bend = (inside.X / inside.Y) / (above.X / above.Y);
Console.WriteLine($"tan ratio {bend:0.000}, eps2 / eps1 = {e2 / e1:0.000}");
Check(Math.Abs(bend - e2 / e1) < 1e-9, "refraction of E");
```

```text
tan ratio 4.000, eps2 / eps1 = 4.000
```

### Answer

The tangential part of $\vec E$ and the normal part of $\vec D$ pass unchanged (with no free charge), so the normal part of $\vec E$ jumps and the lines bend away from the normal on the side of larger $\varepsilon$. The same conditions, applied to waves, give reflection and refraction (8.3).

## Limits

$\varepsilon_r$ is treated as a constant; real materials depend on frequency and sometimes on direction.

## Exercises

1. Field just inside a perfect conductor, and tangential field just outside?
2. $\vec B$ at the interface between two non magnetic materials without surface current?

### Solutions

1. Zero, and zero: $\vec E$ leaves a conductor at right angles.
2. Continuous, both components.

## Summary

- Normal $D$, normal $B$, tangential $E$ and $H$: continuous without free surface charge or current.
- Field lines refract.
