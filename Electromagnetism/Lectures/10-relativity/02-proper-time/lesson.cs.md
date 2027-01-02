# 10.2 Proper time: moving clocks

**Question.** A particle that lives two microseconds is made 15 km up. How does it reach the ground?

**You need:** 10.1. **You get:** proper time along any motion.

## The idea

A clock carried along a path measures its **proper time**

$$\tau=\int\sqrt{1-\frac{v(t)^2}{c^2}}\;dt \tag{1}$$

which is never longer than the time $t$ of the frame in which $v$ is measured. The invariant interval $c^2d\tau^2=c^2dt^2-dx^2$ is the same for every observer.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.ProperTime(speed, from, to)` is (1) for any speed; `Gamma` and `ConstantForceSpeed` give the factor and the motion at constant acceleration.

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

A muon with a mean life of 2.197 µs; its speed and height here are examples.

```ndsharp
double beta = 0.999, height = 15e3, life = 2.197e-6;
double t = height / (beta * C0), tau = Relativity.ProperTime(_ => beta * C0, 0.0, t);
Console.WriteLine($"time in the ground frame {t * 1e6:0.0} us, on the muon's clock {tau * 1e6:0.00} us (gamma = {Relativity.Gamma(beta):0.0})");
Console.WriteLine($"surviving: {Math.Exp(-tau / life):P1} (without dilation {Math.Exp(-t / life):E1})");
Check(Math.Abs(tau * Relativity.Gamma(beta) / t - 1) < 1e-12, "constant speed");
```

```text
time in the ground frame 50.1 us, on the muon's clock 2.24 us (gamma = 22.4)
surviving: 36.1 % (without dilation 1.3E-010)
```

## The travelling twin

A trip with a steady 1 g felt on board: speed up, slow down, and the same back. Each quarter lasts a chosen time on the clock at home.

```ndsharp
double g = 9.81, year = 365.25 * 86400;
var years = Linspace(0.1, 10, 60);
var ship = years.Select(y => 4 * Relativity.ProperTime(s => Relativity.ConstantForceSpeed(g, s), 0.0, y * year) / year).ToArray();
NewFigure(8, 4);
Plot(years.Select(y => 4 * y).ToArray(), years.Select(y => 4 * y).ToArray(), "#8c8c8c", 1, label: "at home");
Plot(years.Select(y => 4 * y).ToArray(), ship, "#2a78d6", 2, label: "on board");
XLabel("duration of the trip at home (years)"); YLabel("years elapsed"); Legend("upper left");
ShowFigure();
Console.WriteLine($"40 years at home are {ship[^1]:0.0} years on board");
Check(ship.Zip(years).All(p => p.First < 4 * p.Second), "the traveller is younger");
```

![Figure 1](lesson.cs_images/cell-008-1.png)

```text
40 years at home are 11.7 years on board
```

### Answer

Its clock runs slow by $\gamma$: only a few lifetimes pass on board while the ground counts many. Seen from the muon, the 15 km are contracted.

## Limits

Equation (1) holds for accelerated clocks too. Gravity also changes the rate of clocks: that needs general relativity.

## Exercises

1. At which speed does a clock run at half rate?
2. Which twin is younger, and why is the situation not symmetric?

### Solutions

1. $v=\sqrt3/2\,c$.
2. The traveller: they accelerate and change inertial frame, the one at home does not.

## Summary

- $d\tau=dt\sqrt{1-v^2/c^2}$.
- The straight path in spacetime has the longest proper time.
