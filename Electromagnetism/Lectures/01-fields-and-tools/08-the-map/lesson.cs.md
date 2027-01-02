# 1.8 The map of the laws

**Question.** Lists of "the laws of electromagnetism" have eight, twelve or more entries. How many are independent?

**You need:** 1.2 to 1.5. **You get:** the plan of the course.

## The idea

The core is **four equations and one force**. In integral form, and at a point:

| Law | Integral form | Local form | Lesson |
|---|---|---|---|
| Gauss, electric | $\oint\vec E\cdot d\vec A = q/\varepsilon_0$ | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | 2.3 |
| Gauss, magnetic | $\oint\vec B\cdot d\vec A = 0$ | $\nabla\cdot\vec B=0$ | 5.2 |
| Faraday | $\oint\vec E\cdot d\vec l = -\int\partial_t\vec B\cdot d\vec A$ | $\nabla\times\vec E=-\partial_t\vec B$ | 6.2 |
| Ampère–Maxwell | $\oint\vec B\cdot d\vec l = \mu_0 I+\mu_0\varepsilon_0\int\partial_t\vec E\cdot d\vec A$ | $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ | 7.2 |
| Lorentz force | | $\vec F=q(\vec E+\vec v\times\vec B)$ | 7.4 |

The others **follow** or describe **matter**:

- Coulomb's law is the static field of a point charge (2.1); charge conservation follows from Gauss and Ampère–Maxwell (7.2);
- Poynting's theorem (energy, 7.7) and the boundary conditions (4.2) follow from the four;
- Ohm's law $\vec J=\sigma\vec E$ is a property of some materials, not a law of the fields (4.4);
- "Maxwell–Ampère" and "Ampère–Maxwell" are one equation under two names.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

Each row of the table has its code in the library: `Electrostatics`, `Magnetostatics`, `Induction`, `Maxwell`, `ChargeDynamics`, `FieldEnergy`, `Waves`, `Radiation`, `Relativity`. `Maxwell.Residuals` says how far two given fields are from solving the four equations.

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

A check that ties two of the tools together: the field of a fluid that goes round and out, $\vec F=(x-y,\;x+y,\;0)$.

```ndsharp
var F = Fields.Linear(V(1, -1), V(1, 1), V(0, 0));
NewFigure(6, 6);
Arrows(F, 1.6, 11);
Circle(1, color: "#eb6834", width: 2);
Frame(1.6);
Title("the outflow is flux, the turning is circulation");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The two local numbers of the field. Each of Maxwell's four equations fixes one of them, for $\vec E$ or for $\vec B$.

```ndsharp
var p0 = V(0.4, -0.3);
Console.WriteLine($"divergence {VectorCalculus.Divergence(F, p0):0.000}");
var c = VectorCalculus.Curl(F, p0);
Console.WriteLine($"curl ({c.X:0.000}, {c.Y:0.000}, {c.Z:0.000})");
```

```text
divergence 2.000
curl (0.000, 0.000, 2.000)
```

## Check

The circulation round the unit circle is the curl times the area, $2\pi$.

```ndsharp
double around = VectorCalculus.LineIntegral(F, Curves.Circle(V(0, 0), 1.0));
Console.WriteLine($"circulation {around:0.000}");
Check(Math.Abs(around - 2 * Math.PI) < 1e-4, "Stokes on the unit disc");
```

```text
circulation 6.283
```

### Answer

Four field equations and one force law. A vector field is pinned down, with suitable conditions far away, by its divergence and its curl: that is why there are two equations for $\vec E$ and two for $\vec B$. The rest of the usual lists are consequences, special cases or properties of materials.

## Limits

This is **classical** electromagnetism. Very weak light and atoms need quantum theory. Inside materials the equations are usually written with $\vec D$ and $\vec H$ (4.2).

## Exercises

1. Which of the four equations contain a time derivative?
2. Which ones involve the sources $\rho$ and $\vec J$?

### Solutions

1. Faraday and Ampère–Maxwell.
2. Gauss electric ($\rho$) and Ampère–Maxwell ($\vec J$).

## Summary

- Four equations say how fields are made; the Lorentz force says what they do.
- Divergence and curl are the two things a law can fix.
