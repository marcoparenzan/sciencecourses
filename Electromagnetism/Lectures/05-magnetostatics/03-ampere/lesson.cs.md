# 5.3 Ampère's law

**Question.** What is the circulation of the magnetic field round a loop?

**You need:** 1.2, 5.1. **You get:** Ampère's law for steady currents, and the solenoid.

## The idea

For **steady** currents

$$\oint_C\vec B\cdot d\vec l = \mu_0 I_{\text{through}}\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J \tag{1}$$

Only the current **linked** with the loop counts. Its sign follows the right hand rule. With symmetry it gives the field at once: long wire $\mu_0I/2\pi r$, long solenoid with $n$ turns per metre $\mu_0 n I$. When currents change in time it needs one more term (7.2).

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.LineIntegral` of `Fields.WireAlongZ` is the left side of (1); `Magnetostatics.SolenoidAxis` adds the loops of a solenoid.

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

A wire coming out of the page and three loops.

```ndsharp
var B = Fields.WireAlongZ(1.0);
NewFigure(6, 6);
Arrows(B, 2, 12);
Circle(0.5, color: "#eb6834", width: 2);
Plot([-1.2, 1.2, 1.2, -1.2, -1.2], [-1.2, -1.2, 1.2, 1.2, -1.2], "#1b9e5a", 2);
Circle(0.4, 1.4, 1.4, "#8250c4", 2);
Dot2(0, 0);
Frame(2);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The three circulations, in units of $\mu_0 \cdot 1$ A.

```ndsharp
double circle = VectorCalculus.LineIntegral(B, Curves.Circle(V(0, 0), 0.5));
Vector3<double>[] corners = [V(-1.2, -1.2), V(1.2, -1.2), V(1.2, 1.2), V(-1.2, 1.2), V(-1.2, -1.2)];
double square = Enumerable.Range(0, 4).Sum(i => VectorCalculus.LineIntegral(B, Curves.Segment(corners[i], corners[i + 1])));
double aside = VectorCalculus.LineIntegral(B, Curves.Circle(V(1.4, 1.4), 0.4));
Console.WriteLine($"circle {circle / Mu0:0.0000}, square {square / Mu0:0.0000}, loop aside {Math.Abs(aside) / Mu0:0.0000}");
```

```text
circle 1.0000, square 1.0000, loop aside 0.0000
```

## Check

A solenoid: 1000 turns, 1 m long, radius 5 cm, 1 A. Add the fields of the loops (5.1) at the centre.

```ndsharp
double total = Magnetostatics.SolenoidAxis(1.0, 1000, 0.05, 1.0, 0.0);
Console.WriteLine($"sum of loops {total * 1e3:0.0000} mT, mu0 n I {Mu0 * 1000 * 1e3:0.0000} mT");
Check(Math.Abs(total / (Mu0 * 1000) - 1) < 0.01, "solenoid");
```

```text
sum of loops 1.2504 mT, mu0 n I 1.2566 mT
```

### Answer

The circulation is $\mu_0$ times the current linked with the loop: the same for the circle and the square, zero for the loop aside. With symmetry this gives the field, as Gauss's law does for charges.

## Limits

As written it holds only for steady currents. Applied to a charging capacitor it gives two different answers: 7.2 repairs it.

## Exercises

1. A loop encircles two wires with opposite currents $I$. Circulation?
2. Field inside a hollow pipe carrying current along its length?

### Solutions

1. Zero.
2. Zero: no current is linked with a loop inside.

## Summary

- $\oint\vec B\cdot d\vec l = \mu_0 I$.
- Solenoid: $B=\mu_0 nI$.
