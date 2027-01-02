# 7.4 The Lorentz force

**Question.** What do the fields do to a moving charge?

**You need:** 1.1, 2.1. **You get:** the force law, and an integrator that keeps the energy.

## The idea

$$\vec F = q\,(\vec E + \vec v\times\vec B) \tag{1}$$

The magnetic part is perpendicular to the velocity: it **turns** the path and does no work. In a uniform $\vec B$, with $\vec v$ across it, the path is a circle:

$$r = \frac{mv}{|q|B},\qquad T = \frac{2\pi m}{|q|B} \tag{2}$$

The period does not depend on the speed. To follow a charge numerically, the **Boris** method rotates the velocity instead of pushing it, so the speed stays exact.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`ChargeDynamics.LorentzForce` is (1); `ChargeDynamics.Boris` and `Orbit` follow a charge; `CyclotronRadius` and `CyclotronFrequency` are (2).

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

Units with $q/m = 1$, $B = 1$ out of the page, speed 1: a circle of radius 1. Two methods with 40 steps per turn, five turns.

```ndsharp
static (double[] X, double[] Y, T Speed) Orbit<T>(bool boris, int turns = 5, int perTurn = 40) where T : IFloatingPointIeee754<T>
{
    T h = T.CreateChecked(2) * T.Pi / T.CreateChecked(perTurn);
    var b = new Vector3<T>(T.Zero, T.Zero, T.One);
    var r = new Vector3<T>(T.Zero, T.One, T.Zero);
    var v = new Vector3<T>(T.One, T.Zero, T.Zero);
    var xs = new List<double> { 0 };
    var ys = new List<double> { 1 };
    for (int i = 0; i < turns * perTurn; i++)
    {
        if (boris) (r, v) = ChargeDynamics.Boris(r, v, Vector3<T>.Zero, b, T.One, h);
        else
        {
            v += ChargeDynamics.LorentzForce(T.One, Vector3<T>.Zero, v, b) * h;          // Euler: push along the force
            r += v * h;
        }
        xs.Add(double.CreateChecked(r.X));
        ys.Add(double.CreateChecked(r.Y));
    }
    return (xs.ToArray(), ys.ToArray(), v.Length);
}
var good = Orbit<double>(true);
var bad = Orbit<double>(false, turns: 2);
NewFigure(6, 6);
Plot(bad.X, bad.Y, "#eb6834", 1.5, label: "Euler, 2 turns");
Plot(good.X, good.Y, "#2a78d6", 2, label: "Boris, 5 turns");
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A proton at $10^6$ m/s in 0.1 T.

```ndsharp
double B = 0.1, speed = 1e6;
double frequency = ChargeDynamics.CyclotronFrequency(Qe, B, Mp);
Console.WriteLine($"radius {ChargeDynamics.CyclotronRadius(Mp, speed, Qe, B) * 100:0.00} cm, period {1 / frequency * 1e9:0.0} ns, frequency {frequency / 1e6:0.000} MHz");
```

```text
radius 10.44 cm, period 655.9 ns, frequency 1.525 MHz
```

## Check

The speed after five turns: Boris keeps it in every number type, Euler does not.

```ndsharp
Console.WriteLine($"Boris, float    : {Orbit<float>(true).Speed:0.0000}");
Console.WriteLine($"Boris, double   : {Orbit<double>(true).Speed:0.0000}");
Console.WriteLine($"Boris, Decimal64: {double.CreateChecked(Orbit<Decimal64>(true).Speed):0.0000}");
Console.WriteLine($"Euler, double   : {Orbit<double>(false).Speed:0.0000}");
Check(Math.Abs(Orbit<double>(true).Speed - 1) < 1e-12, "Boris keeps the speed");
```

```text
Boris, float    : 1.0000
Boris, double   : 1.0000
Boris, Decimal64: 1.0000
Euler, double   : 11.4438
```

### Answer

The electric field pushes along itself; the magnetic field pushes across the velocity and only turns it. That is why cyclotrons work with a fixed frequency, and why a plain Euler step, which pushes along the tangent and drifts outwards, invents energy.

## Limits

(2) holds far below the speed of light. An accelerating charge radiates and loses energy, ignored here.

## Exercises

1. Work done by a magnetic field in one turn?
2. How does the radius change if the speed doubles?

### Solutions

1. Zero.
2. It doubles; the period does not change.

## Summary

- $\vec F=q(\vec E+\vec v\times\vec B)$.
- Circle of radius $mv/qB$; Boris keeps the speed.
