# 10.5 The field of a moving charge

**Question.** What is the field of a charge that flies past at nearly the speed of light?

**You need:** 10.1, 9.1. **You get:** the flattened Coulomb field.

## The idea

Boost the Coulomb field. For a charge now at the origin moving along $x$:

$$\vec E=\frac{q}{4\pi\varepsilon_0}\frac{\gamma\,\vec r}{(\gamma^2x^2+y^2+z^2)^{3/2}}, \qquad \vec B=\frac{\vec v\times\vec E}{c^2} \tag{1}$$

It points from the **present** position, weaker ahead by $1/\gamma^2$ and stronger sideways by $\gamma$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.MovingChargeField(q, β, p)` is (1); `Radiation.LienardWiechert` computes the same from the retarded time.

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

The strength at a fixed distance, as a polar curve.

```ndsharp
var th = Linspace(0, 2 * Math.PI, 361);
NewFigure(7, 6);
foreach (var (beta, color) in new[] { (0.0, "#8c8c8c"), (0.6, "#2a78d6"), (0.9, "#eb6834") })
{
    var size = th.Select(a => Relativity.MovingChargeField(1 / K, beta, V(Math.Cos(a), Math.Sin(a))).Length).ToArray();
    Plot(th.Select((a, i) => size[i] * Math.Cos(a)).ToArray(), th.Select((a, i) => size[i] * Math.Sin(a)).ToArray(), color, 2, label: $"beta = {beta}");
}
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

Against the retarded fields of the same uniform motion.

```ndsharp
var motion = Trajectories.Uniform(0.8);
foreach (var p in new[] { V(1, 0), V(0, 1), V(0.5, -0.7) })
{
    var (e, b) = Radiation.LienardWiechert(1e-9, motion.Position, motion.Velocity, motion.Acceleration, p, 0.0);
    var closed = Relativity.MovingChargeField(1e-9, 0.8, p);
    Console.WriteLine($"at ({p.X}, {p.Y}): retarded {e.Length:0.0000}, closed form {closed.Length:0.0000} V/m");
    Check((e - closed).Length < 1e-5, "same field");
}
```

```text
at (1, 0): retarded 3.2355, closed form 3.2355 V/m
at (0, 1): retarded 14.9793, closed form 14.9793 V/m
at (0.5, -0.7): retarded 9.9962, closed form 9.9962 V/m
```

### Answer

A Coulomb field squeezed into a disc across the motion: a short, strong pulse for anyone it passes.

## Limits

Uniform motion for all past time. A sudden stop or turn leaves the disc flying on as radiation.

## Exercises

1. By what factor is the sideways field larger at $\beta=0.9$?
2. Does a uniformly moving charge radiate?

### Solutions

1. $\gamma=2.29$.
2. No: its field falls as $1/r^2$.

## Summary

- Sideways $\times\gamma$, ahead $\div\gamma^2$.
- Radial from the present position.
