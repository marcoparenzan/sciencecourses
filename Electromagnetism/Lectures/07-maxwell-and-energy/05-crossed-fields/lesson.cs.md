# 7.5 Crossed fields: drift and velocity selector

**Question.** A charge in an electric and a magnetic field at right angles goes sideways. Why?

**You need:** 7.4. **You get:** the E×B drift and the velocity selector.

## The idea

With uniform $\vec E\perp\vec B$, there is a velocity at which the two forces cancel:

$$\vec v_d = \frac{\vec E\times\vec B}{B^2},\qquad |v_d| = E/B \tag{1}$$

Any motion is that **drift** plus a circle. The drift is the same for all charges, of either sign and any mass. A charge entering with exactly $v = E/B$ goes straight: a **velocity selector**.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`ChargeDynamics.Orbit` follows the charge with the Boris step; `ChargeDynamics.Drift` is (1).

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

Units with $q/m=1$: $E = 0.5$ upwards, $B = 1$ out of the page. Three initial speeds.

```ndsharp
static (double[] X, double[] Y) Path(double v0)
{
    var orbit = ChargeDynamics.Orbit(V(0, 0), V(v0, 0), V(0, 0.5), V(0, 0, 1), 1.0, 2 * Math.PI / 200, 600);
    return (orbit.X, orbit.Y);
}
NewFigure(10, 4);
var colors = new[] { "#2a78d6", "#1b9e5a", "#eb6834" };
var speeds = new[] { 0.0, 0.5, 1.0 };
for (int k = 0; k < 3; k++) { var path = Path(speeds[k]); Plot(path.X, path.Y, colors[k], 2, label: $"v0 = {speeds[k]}"); }
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The mean velocity along $x$ over three turns, against $E/B = 0.5$.

```ndsharp
foreach (var v0 in speeds)
{
    var path = Path(v0);
    Console.WriteLine($"v0 = {v0}: mean drift {path.X[^1] / (3 * 2 * Math.PI):0.000}, height {Math.Max(Math.Abs(path.Y.Max()), Math.Abs(path.Y.Min())):0.000}");
}
```

```text
v0 = 0: mean drift 0.500, height 1.000
v0 = 0.5: mean drift 0.500, height 0.000
v0 = 1: mean drift 0.500, height 1.000
```

## Check

A selector with $E = 10^5$ V/m and $B = 0.1$ T passes $10^6$ m/s: there the force is zero.

```ndsharp
var force = ChargeDynamics.LorentzForce(1.0, V(0, 1e5), V(1e6, 0), V(0, 0, 0.1));
Console.WriteLine($"force per coulomb at E/B: {force.Length:0.000} V/m");
var drift = ChargeDynamics.Drift(V(0, 1e5), V(0, 0, 0.1));
Console.WriteLine($"E x B / B^2 = ({drift.X:0}, {drift.Y:0}) m/s");
Check(force.Length < 1e-9 && Math.Abs(drift.X - 1e6) < 1e-6, "selector");
```

```text
force per coulomb at E/B: 0.000 V/m
E x B / B^2 = (1000000, 0) m/s
```

### Answer

Where the electric field speeds the charge up, its circle gets wider, where it slows it down, narrower: the circle does not close and moves sideways, at $E/B$. The same drift for ions and electrons moves whole plasmas.

## Limits

With $E > cB$ the drift would exceed the speed of light: then there is no drift frame and the charge keeps accelerating.

## Exercises

1. Does a negative charge drift the other way?
2. Speed selected by 300 V/m and 1 mT?

### Solutions

1. No: $q$ does not appear in (1).
2. $3\times10^5$ m/s.

## Summary

- Drift $\vec E\times\vec B/B^2$, independent of charge and mass.
- Straight path only at $v=E/B$.
