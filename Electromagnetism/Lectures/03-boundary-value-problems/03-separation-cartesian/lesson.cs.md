# 3.3 Separation of variables: the slot

**Question.** Two grounded plates and an end held at a voltage: can the potential between them be written as a formula?

**You need:** 3.2, Fourier series. **You get:** the method of separation of variables.

## The idea

Take $V(0,y)=V_0$, $V(x,0)=V(x,a)=0$, and $V\to0$ for large $x$. Look for solutions $X(x)Y(y)$ of Laplace's equation: $X''/X=-Y''/Y=k^2$. The walls force $k=n\pi/a$, infinity forces the falling exponential. A sum of them can fit the end:

$$V=\frac{4V_0}{\pi}\sum_{n\ \text{odd}}\frac1n\,e^{-n\pi x/a}\sin\frac{n\pi y}{a} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.Slot(x, y, a, V0, terms)` is (1) cut at a number of terms.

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

The potential along the end, with more and more terms.

```ndsharp
var y = Linspace(0, 1, 401);
NewFigure(8, 4);
string[] colors = ["#2a78d6", "#1b9e5a", "#eb6834"];
int[] counts = [1, 5, 40];
for (int k = 0; k < 3; k++) Plot(y, y.Select(s => BoundaryValues.Slot(0, s, 1.0, 1.0, counts[k])).ToArray(), colors[k], 2, label: $"{counts[k]} terms");
XLabel("y / a"); YLabel("V / V0 at x = 0"); Legend("lower center");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Down the slot one term is soon enough.

```ndsharp
foreach (var x in new[] { 0.1, 0.5, 1.0 })
    Console.WriteLine($"x = {x} a: 1 term {BoundaryValues.Slot(x, 0.5, 1.0, 1.0, 1):0.00000}, 40 terms {BoundaryValues.Slot(x, 0.5, 1.0, 1.0, 40):0.00000}");
```

```text
x = 0.1 a: 1 term 0.92998, 40 terms 0.80321
x = 0.5 a: 1 term 0.26468, 40 terms 0.26096
x = 1 a: 1 term 0.05502, 40 terms 0.05499
```

## Check

The series has a closed form, $V=\frac{2V_0}{\pi}\arctan\frac{\sin(\pi y/a)}{\sinh(\pi x/a)}$.

```ndsharp
double series = BoundaryValues.Slot(0.3, 0.4, 1.0, 1.0, 200);
double closed = 2 / Math.PI * Math.Atan(Math.Sin(0.4 * Math.PI) / Math.Sinh(0.3 * Math.PI));
Console.WriteLine($"series {series:0.0000000}, closed form {closed:0.0000000}");
Check(Math.Abs(series - closed) < 1e-9, "closed form");
```

```text
series 0.4572113, closed form 0.4572113
```

### Answer

Yes: products of one-variable solutions, each meeting the walls, added with Fourier coefficients to meet the last side.

## Limits

At the corners the boundary value jumps and the series overshoots (Gibbs). The method needs boundaries that are coordinate surfaces.

## Exercises

1. Why does the $n=3$ term matter less at large $x$ than $n=1$?
2. What changes if the end is held at $V_0\sin(\pi y/a)$?

### Solutions

1. It decays three times faster.
2. Only the first term survives, with coefficient $V_0$.

## Summary

- Separate, impose the simple boundaries, expand the last one.
- Fine details on a boundary die out fast away from it.
