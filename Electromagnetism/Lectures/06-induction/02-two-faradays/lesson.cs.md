# 6.2 Moving loops and changing fields

**Question.** A voltage appears when the loop moves and when the field changes. Is it the same physics?

**You need:** 1.5, 6.1. **You get:** motional emf and the induced electric field.

## The idea

Two mechanisms, one flux rule:

- the **conductor moves** in a fixed field: its charges feel $q\,\vec v\times\vec B$, and $\mathcal E = \oint(\vec v\times\vec B)\cdot d\vec l$;
- the **field changes** and nothing moves: there must be an electric field,

$$\oint_{\partial S}\vec E\cdot d\vec l = -\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec E = -\frac{\partial\vec B}{\partial t} \tag{1}$$

(1) is the **Maxwell–Faraday** equation. It holds with or without a wire. Faraday's law for circuits (6.1) is (1) plus the motional part.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.InducedField` is the field of the changing flux; `Induction.MotionalEmf(conductor, velocity, B)` is $\oint(\vec v\times\vec B)\cdot d\vec l$.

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

Inside a long solenoid of radius 1 m the field grows at 1 T/s, outside it is zero. The induced $\vec E$ circles the axis.

```ndsharp
var E = Fields.Induced(1.0, 1.0);
NewFigure(6, 6);
Arrows(E, 2, 12);
Circle(1, color: "#eb6834", width: 2);
Frame(2);
Title("induced E when B (out of the page) grows");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The curl is $-dB/dt$ inside and zero outside, yet the circulation outside is not zero: the loop surrounds the changing flux.

```ndsharp
Console.WriteLine($"curl inside  (r = 0.5): {VectorCalculus.Curl(E, V(0.5, 0)).Z:0.000}");
Console.WriteLine($"curl outside (r = 1.5): {Math.Abs(VectorCalculus.Curl(E, V(1.5, 0)).Z):0.000}");
foreach (var r in new[] { 0.5, 1.5, 3 })
    Console.WriteLine($"circulation at r = {r}: {VectorCalculus.LineIntegral(E, Curves.Circle(V(0, 0), r)):0.000}");
```

```text
curl inside  (r = 0.5): -1.000
curl outside (r = 1.5): 0.000
circulation at r = 0.5: -0.785
circulation at r = 1.5: -3.142
circulation at r = 3: -3.142
```

## Check

The other mechanism: a bar of length 0.2 m slides on rails at 3 m/s in 0.5 T. The force per charge, and the change of the area, give the same voltage.

```ndsharp
double length = 0.2, v = 3, b = 0.5;
double byForce = Induction.MotionalEmf(Curves.Segment(V(0, 0), V(0, length)), Fields.Uniform(V(v, 0)), Fields.Uniform(V(0, 0, b)));
double byFlux = Induction.Emf(time => b * (1 + v * time) * length, 0.05, 0.05);
Console.WriteLine($"v x B along the bar {byForce:0.000} V, -dPhi/dt {byFlux:0.000} V");
Check(Math.Abs(byForce - byFlux) < 1e-9, "motional emf");
```

```text
v x B along the bar -0.300 V, -dPhi/dt -0.300 V
```

### Answer

Two mechanisms that give the same number. A moving conductor: the magnetic force on its charges. A changing field: a new electric field whose circulation is not zero. Which is which depends on the observer, and that observation led to relativity.

## Limits

The flux rule can mislead when the path of the current jumps from one conductor to another (sliding contacts on a disc): then use the force law directly.

## Exercises

1. Induced $E$ at 0.5 m from the axis for $dB/dt = 2$ T/s, inside.
2. Why has a transformer no moving parts?

### Solutions

1. $r/2\cdot dB/dt = 0.5$ V/m.
2. The primary's alternating current changes the flux, which is enough.

## Summary

- $\nabla\times\vec E=-\partial_t\vec B$.
- Induced electric fields are not gradients: voltage depends on the path.
