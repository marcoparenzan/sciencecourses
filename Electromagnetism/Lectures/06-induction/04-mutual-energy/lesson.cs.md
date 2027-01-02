# 6.4 Mutual inductance and magnetic energy

**Question.** Two coils with no electrical contact: how much does the current in one affect the other?

**You need:** 6.3, 5.5. **You get:** Neumann's formula and the energy of coupled coils.

## The idea

The flux through loop 2 made by current $I_1$ is $M I_1$, with **Neumann's formula**

$$M=\frac{\mu_0}{4\pi}\oint\oint\frac{d\vec l_1\cdot d\vec l_2}{|\vec r_1-\vec r_2|} \tag{1}$$

symmetric in the two loops. The work to set up the currents is stored as

$$W=\tfrac12L_1I_1^2+\tfrac12L_2I_2^2+MI_1I_2 \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.Mutual(loop1, loop2)` is (1).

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

## Compute

Two coaxial loops of radius 10 cm, at growing distance.

```ndsharp
var first = Loops.About(V(0, 0, 0), 0.1, 2);
var d = Linspace(0.02, 0.4, 39);
var M = d.Select(z => Induction.Mutual(first, Loops.About(V(0, 0, z), 0.1, 2))).ToArray();
NewFigure(8, 4);
Plot(d.Select(z => z * 100).ToArray(), M.Select(v => v * 1e9).ToArray(), "#2a78d6", 2);
XLabel("distance (cm)"); YLabel("M (nH)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

Symmetry, and agreement with the flux $\oint\vec A_1\cdot d\vec l_2$ per ampere.

```ndsharp
var second = Loops.About(V(0.05, 0, 0.1), 0.06, 2);
double m12 = Induction.Mutual(first, second), m21 = Induction.Mutual(second, first);
double flux = VectorCalculus.LineIntegral(Magnetostatics.VectorPotential(first, 1.0, 200), second, 200);
Console.WriteLine($"M12 = {m12 * 1e9:0.000} nH, M21 = {m21 * 1e9:0.000} nH, flux per ampere {flux * 1e9:0.000} nH");
Check(Math.Abs(m12 / m21 - 1) < 1e-9 && Math.Abs(flux / m12 - 1) < 1e-3, "Neumann");
```

```text
M12 = 18.841 nH, M21 = 18.841 nH, flux per ampere 18.841 nH
```

### Answer

By the mutual inductance, which depends only on the geometry of the two loops and is the same both ways. It falls quickly with distance.

## Limits

Thin wires. (1) diverges for a loop with itself: the self-inductance depends on the thickness of the wire. $|M|\le\sqrt{L_1L_2}$.

## Exercises

1. $M$ for two perpendicular concentric loops?
2. Why is $|M|\le\sqrt{L_1L_2}$?

### Solutions

1. Zero.
2. Because (2) cannot be negative for any currents.

## Summary

- $M_{12}=M_{21}$, Neumann.
- Magnetic energy: $\tfrac12\sum M_{ij}I_iI_j$.
