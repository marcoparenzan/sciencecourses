# 5.1 The field of a current: Biot and Savart

**Question.** Currents make magnetic fields. How is the field of a wire of any shape found?

**You need:** 1.1, 2.2. **You get:** the Biot-Savart sum, for a straight wire and a loop.

## The idea

A steady current $I$ is cut into pieces $I\,d\vec l$, and their fields add:

$$\vec B(\vec r) = \frac{\mu_0 I}{4\pi}\int \frac{d\vec l\times(\vec r-\vec r')}{|\vec r-\vec r'|^3} \tag{1}$$

with $\mu_0 \approx 4\pi\times10^{-7}$ H/m. It is the magnetic counterpart of Coulomb's law, with a cross product: the field goes **round** the current, by the right hand rule. Two results worth knowing: at a distance $r$ from a long wire $B = \mu_0 I/2\pi r$; on the axis of a loop of radius $R$, $B = \mu_0 I R^2/2(R^2+z^2)^{3/2}$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.BiotSavart(wire, current)` is the sum (1) over any `Curve<T>`; `LoopAxis` and `WireField` are the two formulas.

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

A loop of radius 1 m around the $x$ axis, cut by the plane of the page at the two dots. Current 1 A.

```ndsharp
var B = Magnetostatics.BiotSavart(Loops.About(V(0, 0), 1.0, 0), 1.0);
NewFigure(6, 6);
Arrows(B, 2, 12);
foreach (var y in new[] { -0.75, -0.45, -0.15, 0.15, 0.45, 0.75 })
{
    FieldLine(B, 0, y, 2);
    FieldLine(B, 0, y, 2, sense: -1);
}
Dot2(0, 1); Dot2(0, -1);
Frame(2);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The loop on its axis, against the formula.

```ndsharp
foreach (var x in new[] { 0.0, 1, 3 })
    Console.WriteLine($"x = {x} m: sum {B(V(x, 0)).X * 1e9:0.000} nT, formula {Magnetostatics.LoopAxis(1.0, 1.0, x) * 1e9:0.000} nT");
```

```text
x = 0 m: sum 628.247 nT, formula 628.319 nT
x = 1 m: sum 222.119 nT, formula 222.144 nT
x = 3 m: sum 19.867 nT, formula 19.869 nT
```

## Check

A straight wire along $z$, 200 m long, seen from 0.5 m.

```ndsharp
var straight = new Curve<double>(t => V(0, 0, Math.Sinh(t)), -Math.Asinh(100), Math.Asinh(100));
double sum = Magnetostatics.BiotSavart(straight, 1.0, 2000)(V(0.5, 0)).Y, formula = Magnetostatics.WireField(1.0, V(0.5, 0)).Y;
Console.WriteLine($"sum {sum * 1e9:0.000} nT, long wire {formula * 1e9:0.000} nT");
Check(Math.Abs(sum / formula - 1) < 1e-3, "long wire");
```

```text
sum 399.995 nT, long wire 400.000 nT
```

### Answer

Cut the wire into short pieces and add (1). The field circles the wire; a loop gathers it into a beam through the middle, the shape of a small magnet's field.

## Limits

(1) is for **steady** currents. A single piece of wire is not a current on its own: only closed circuits (or wires going to infinity) make sense.

## Exercises

1. Field at the centre of a loop of radius 10 cm with 1 A?
2. Two parallel wires carry current the same way: where is the field zero?

### Solutions

1. $\mu_0/0.2 \approx 6.3\ \mu$T.
2. Half way between them.

## Summary

- $d\vec B \propto I\,d\vec l\times\hat r/r^2$.
- Long wire $\mu_0I/2\pi r$; the field goes round the current.
