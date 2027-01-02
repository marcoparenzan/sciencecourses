# 5.5 The vector potential

**Question.** B has no sources. Is there a potential for it, as V for E?

**You need:** 5.1, 1.7. **You get:** the field A with B = curl A.

## The idea

Since $\nabla\cdot\vec B=0$, one can write

$$\vec B=\nabla\times\vec A, \qquad \vec A(\vec r)=\frac{\mu_0I}{4\pi}\oint\frac{d\vec l'}{|\vec r-\vec r'|} \tag{1}$$

$\vec A$ is not unique: adding a gradient changes nothing (**gauge freedom**). With $\nabla\cdot\vec A=0$ Ampère's law becomes $\nabla^2\vec A=-\mu_0\vec J$, three Poisson equations. The flux of $\vec B$ through a surface is the circulation of $\vec A$ round its rim.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.VectorPotential(wire, I)` is (1); `Fields.CurlOf(A)` is its curl; `Magnetostatics.BiotSavart` is the field computed directly; `Fields.Monopole(g)` is the potential of the last section.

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

$\vec A$ of a loop goes round the axis like the current.

```ndsharp
var loop = Loops.About(V(0, 0), 1.0, 2);
var A = Magnetostatics.VectorPotential(loop, 1.0);
NewFigure(6, 6);
Arrows(A, 2, 12, "#2a78d6");
Circle(1, color: "#eb6834", width: 2);
Frame(2);
Title("A of a loop, in its plane");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

The curl of $\vec A$ against Biot–Savart, and the flux through a disc of radius 0.5 m.

```ndsharp
var B = Magnetostatics.BiotSavart(loop, 1.0);
var curl = Fields.CurlOf(A);
foreach (var p in new[] { V(0, 0, 0), V(0.3, 0.2, 0.5) })
{
    var a = curl(p); var b = B(p);
    Console.WriteLine($"curl A z = {a.Z * 1e9:0.000} nT, Biot-Savart {b.Z * 1e9:0.000} nT");
    Check((a - b).Length < 2e-9, "B = curl A");
}
double flux = VectorCalculus.Flux(B, Surfaces.Disc(V(0, 0), 0.5), 40);
double around = VectorCalculus.LineIntegral(A, Curves.Circle(V(0, 0), 0.5), 400);
Console.WriteLine($"flux {flux * 1e9:0.00} nWb, circulation of A {around * 1e9:0.00} nWb");
Check(Math.Abs(flux / around - 1) < 0.005, "Stokes");
```

```text
curl A z = 628.247 nT, Biot-Savart 628.247 nT
curl A z = 445.855 nT, Biot-Savart 445.855 nT
flux 547.97 nWb, circulation of A 548.55 nWb
```

## A magnetic monopole

No one has found one, but it can be written down: a potential whose curl is $g\hat r/4\pi r^2$. It must be singular somewhere, here on the negative $z$ axis (Dirac's string): with a regular $\vec A$ everywhere the flux through a closed surface would be zero.

```ndsharp
double g = 1;
var Bm = Fields.CurlOf(Fields.Monopole(g));
foreach (var p in new[] { V(1, 0), V(0, 0, 2), V(0.6, 0, 0.8) })
{
    var got = Bm(p);
    var expected = p * (g / (4 * Math.PI * Math.Pow(p.Length, 3)));
    Console.WriteLine($"at ({p.X}, {p.Y}, {p.Z}): curl A = ({got.X:0.00000}, {got.Y:0.00000}, {got.Z:0.00000})");
    Check((got - expected).Length < 1e-6, "monopole field");
}
```

```text
at (1, 0, 0): curl A = (0.07958, 0.00000, -0.00000)
at (0, 0, 2): curl A = (0.00000, 0.00000, 0.01989)
at (0.6, 0, 0.8): curl A = (0.04775, 0.00000, 0.06366)
```

### Answer

Yes, a vector one: $\vec B=\nabla\times\vec A$, fixed only up to a gradient. It is often easier to compute than $\vec B$, and it is the object that survives in relativity and quantum theory.

## Limits

For currents that go to infinity (1) diverges and $\vec A$ must be chosen otherwise. A magnetic monopole would make a single regular $\vec A$ impossible.

## Exercises

1. A potential for a uniform field $B_0\hat z$?
2. Outside a long solenoid $\vec B=0$. Is $\vec A=0$?

### Solutions

1. $\tfrac12B_0(-y,x,0)$.
2. No: its circulation round the solenoid equals the flux inside.

## Summary

- $\vec B=\nabla\times\vec A$ because $\nabla\cdot\vec B=0$.
- Flux of $\vec B$ = circulation of $\vec A$.
