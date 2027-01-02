# 1.2 Along a path: line integrals and circulation

**Question.** Half of the laws contain a sum along a closed curve. What does it measure?

**You need:** 1.1. **You get:** the line integral and the circulation, computed.

## The idea

Cut a path into small steps $d\vec l$. At each one take the part of the field **along** the step, and add:

$$\int_C \vec F \cdot d\vec l \approx \sum_i \vec F(\vec r_{i+1/2}) \cdot (\vec r_{i+1} - \vec r_i) \tag{1}$$

If $\vec F$ is a force, this is the work. On a **closed** path it is the **circulation** $\oint_C \vec F\cdot d\vec l$: how much the field goes round.

A field that is the gradient of a potential, $\vec F = \nabla f$, gives $f(\text{end}) - f(\text{start})$: the path does not matter and the circulation is zero.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.LineIntegral(field, curve)` is sum (1). `Curves.Circle` and `Curves.Segment` give paths; `Curve<T>` takes any $\vec r(t)$.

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

Two fields and the unit circle: one goes round, one goes out.

```ndsharp
var Swirl = Fields.Linear(V(0, -1), V(1, 0), V(0, 0));
var Out = Fields.Linear(V(1, 0), V(0, 1), V(0, 0));
NewFigure(10, 5);
Subplot(1, 2, 1); Arrows(Swirl, 1.6, 11); Circle(1, color: "#eb6834", width: 2); Frame(1.6); Title("swirl (-y, x)");
Subplot(1, 2, 2); Arrows(Out, 1.6, 11); Circle(1, color: "#eb6834", width: 2); Frame(1.6); Title("outflow (x, y)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Circulation round circles of three radii.

```ndsharp
foreach (var radius in new[] { 0.5, 1.0, 2.0 })
{
    var circle = Curves.Circle(V(0, 0), radius);
    double s = VectorCalculus.LineIntegral(Swirl, circle);
    double o = VectorCalculus.LineIntegral(Out, circle);
    Console.WriteLine($"radius {radius}: swirl {s:0.000} (2 pi r^2 = {2 * Math.PI * radius * radius:0.000}), outflow {Math.Abs(o):0.000}");
}
```

```text
radius 0.5: swirl 1.571 (2 pi r^2 = 1.571), outflow 0.000
radius 1: swirl 6.283 (2 pi r^2 = 6.283), outflow 0.000
radius 2: swirl 25.133 (2 pi r^2 = 25.133), outflow 0.000
```

## Check

$(x,y) = \nabla\,\frac{x^2+y^2}{2}$, so from $(1,0)$ to $(0,2)$ any path gives $\frac{4-1}{2} = 1.5$.

```ndsharp
double a = VectorCalculus.LineIntegral(Out, Curves.Segment(V(1, 0), V(0, 2)));
double b = VectorCalculus.LineIntegral(Out, Curves.Segment(V(1, 0), V(0, 0))) + VectorCalculus.LineIntegral(Out, Curves.Segment(V(0, 0), V(0, 2)));
Console.WriteLine($"straight {a:0.000}, through the origin {b:0.000}");
Check(Math.Abs(a - 1.5) < 1e-6 && Math.Abs(b - 1.5) < 1e-6, "the path does not matter");
```

```text
straight 1.500, through the origin 1.500
```

### Answer

The circulation measures how much the field runs along the loop. The swirl has circulation $2\pi r^2$, twice the area of the circle (1.5 explains the 2); the outflow has none, whatever the radius. Faraday's law and Ampère's law are statements about circulations, of $\vec E$ and of $\vec B$.

## Limits

The sum is an approximation: halving the step divides the error by about four on a smooth path. A corner or a field that blows up on the path needs more care.

## Exercises

1. What is the circulation of a constant field round any closed path?
2. What happens to the integral if the path is walked backwards?

### Solutions

1. Zero: a constant field is the gradient of $\vec F\cdot\vec r$.
2. It changes sign.

## Summary

- $\int_C \vec F\cdot d\vec l$ adds the part of the field along the path.
- Round a closed path it is the circulation.
- Gradient fields have zero circulation.
