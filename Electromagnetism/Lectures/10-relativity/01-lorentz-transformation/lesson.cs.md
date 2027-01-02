# 10.1 The Lorentz transformation

**Question.** Maxwell's equations give light one speed. Seen from which frame?

**You need:** 8.2. **You get:** the transformation that keeps c the same for everybody.

## The idea

Every inertial frame finds the same laws and the same $c$. For a frame moving at $v=\beta c$ along $x$:

$$ct'=\gamma(ct-\beta x),\quad x'=\gamma(x-\beta ct),\quad \gamma=\frac1{\sqrt{1-\beta^2}} \tag{1}$$

The interval $(ct)^2-x^2-y^2-z^2$ is the same for all. Moving clocks run slow by $\gamma$, and velocities add as $(u+v)/(1+uv/c^2)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Gamma`, `Boost` on a `FourVector<T>` $(ct,x,y,z)$, and `AddVelocities`.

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

```ndsharp
foreach (var beta in new[] { 0.1, 0.6, 0.99 })
    Console.WriteLine($"beta = {beta}: gamma = {Relativity.Gamma(beta):0.0000}");
var event1 = new FourVector<double>(5, 3, 1, 0);
var seen = Relativity.Boost(event1, 0.6);
Console.WriteLine($"event (5, 3, 1, 0) seen at 0.6 c: ({seen.T0:0.###}, {seen.X:0.###}, {seen.Y:0.###}, {seen.Z:0.###})");
Console.WriteLine($"interval {event1.Square:0.000} and {seen.Square:0.000}");
Check(Math.Abs(event1.Square - seen.Square) < 1e-12, "invariant interval");
```

```text
beta = 0.1: gamma = 1.0050
beta = 0.6: gamma = 1.2500
beta = 0.99: gamma = 7.0888
event (5, 3, 1, 0) seen at 0.6 c: (4, 0, 1, 0)
interval 15.000 and 15.000
```

## Light stays light

A flash seen from a fast frame, and two speeds added.

```ndsharp
var light = Relativity.Boost(new FourVector<double>(1, 1, 0, 0), 0.9);
Console.WriteLine($"x'/ct' = {light.X / light.T0:0.000000}");
Console.WriteLine($"0.9 c + 0.9 c = {Relativity.AddVelocities(0.9, 0.9):0.00000} c, 0.5 c + c = {Relativity.AddVelocities(0.5, 1.0):0.00000} c");
Check(Math.Abs(light.X / light.T0 - 1) < 1e-12, "speed of light");
```

```text
x'/ct' = 1.000000
0.9 c + 0.9 c = 0.99448 c, 0.5 c + c = 1.00000 c
```

### Answer

From every inertial frame. Space and time must then mix as in (1), and no sum of speeds goes beyond $c$.

## Limits

Frames without acceleration and no gravity. The everyday addition $u+v$ is the limit for $\beta\ll1$.

## Exercises

1. A muon at $\gamma=10$ lives $2.2\,\mu$s in its frame: how far does it go?
2. Are two events simultaneous in one frame simultaneous in all?

### Solutions

1. About 6.6 km.
2. No, unless they happen at the same $x$.

## Summary

- (1) keeps $c$ and the interval.
- Time dilation, length contraction, velocity addition.
