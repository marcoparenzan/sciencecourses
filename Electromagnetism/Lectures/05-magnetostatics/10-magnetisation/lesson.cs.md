# 5.10 Magnetic materials: M and H

**Question.** Why does an iron core multiply the field of a coil?

**You need:** 5.7, 5.3. **You get:** magnetisation, H, and dia-, para- and ferromagnets.

## The idea

In matter the atomic dipoles per unit volume are the **magnetisation** $\vec M$. They act as bound currents $\vec J_b=\nabla\times\vec M$. With

$$\vec B=\mu_0(\vec H+\vec M), \qquad \nabla\times\vec H=\vec J_f \tag{1}$$

Ampère's law involves only the free currents. Linearly $\vec M=\chi\vec H$, $\mu_r=1+\chi$: **diamagnets** have a small negative $\chi$, **paramagnets** a small positive one, **ferromagnets** a huge one. A paramagnet follows Langevin: $M/M_s=\coth x-1/x$, with $x=mB/kT$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMatter.Induction(h, m)`, `ToroidField`, `Langevin`, `SphereField`.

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

A toroid of 500 turns, 2 A, radius 10 cm, with different cores (the values of $\mu_r$ are typical, not a datasheet).

```ndsharp
foreach (var (core, mur) in new[] { ("empty", 1.0), ("aluminium", 1.000021), ("copper", 0.99999), ("soft iron", 2000.0) })
    Console.WriteLine($"{core,-10} B = {MagneticMatter.ToroidField(500, 2.0, 0.1, mur):0.000000} T");
```

```text
empty      B = 0.002000 T
aluminium  B = 0.002000 T
copper     B = 0.002000 T
soft iron  B = 4.000000 T
```

## The paramagnet

$M$ saturates when all the dipoles point along the field; at small $x$ it is linear, $x/3$ (Curie's law).

```ndsharp
var x = Linspace(0, 10, 101);
NewFigure(8, 4);
Plot(x, x.Select(MagneticMatter.Langevin).ToArray(), "#2a78d6", 2, label: "Langevin");
Plot(x, x.Select(s => Math.Min(s / 3, 1)).ToArray(), "#8c8c8c", 1.5, "--", "x / 3");
XLabel("m B / k T"); YLabel("M / Ms"); Legend("lower right");
ShowFigure();
Check(Math.Abs(MagneticMatter.Langevin(0.01) - 0.01 / 3) < 1e-6, "Curie");
```

![Figure 1](lesson.cs_images/cell-008-1.png)

### Answer

The core's dipoles line up with $\vec H$ and add their own bound currents, which in iron are thousands of times the current in the coil.

## Limits

Iron is neither linear nor single-valued (5.11), and saturates at about 2 T. A core with an air gap behaves very differently.

## Exercises

1. What are the boundary conditions for $\vec B$ and $\vec H$?
2. Why does a superconductor expel the field?

### Solutions

1. Normal $B$ and tangential $H$ continuous (without surface currents).
2. It is a perfect diamagnet, $\chi=-1$.

## Summary

- $\vec H$ has the free currents as sources.
- Dia: weak, against; para: weak, along; ferro: strong.
