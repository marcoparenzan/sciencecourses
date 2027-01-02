# 6.6 Generators and motors

**Question.** A coil turning in a field makes electricity; fed with electricity it turns. Why is it the same machine?

**You need:** 6.1, 6.2. **You get:** the emf of a generator, the back emf of a motor and the turning field.

## The idea

A coil of $N$ turns turning at $\omega$ has the flux $NBA\cos\omega t$, so

$$\mathcal E=NBA\,\omega\sin\omega t \tag{1}$$

A direct current motor with constant $k$ gives the torque $\tau=kI$ and, turning, the **back emf** $k\omega$:

$$V=IR+k\omega \tag{2}$$

The same $k$ appears in both, which is what keeps the power balanced: $VI=I^2R+\tau\omega$. Three coils 120° apart, fed 120° apart, make a field of constant size that turns: the heart of the alternating current motor.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Machines.GeneratorEmf`, `DiscEmf`, `MotorCurrent`, `MotorTorque`, `MotorSpeed` and `ThreePhaseField`; `Induction.Emf` differentiates any flux.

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

## The generator

Formula (1) against the derivative of the flux through a loop that really turns.

```ndsharp
double B = 0.3, a = 0.2, b = 0.1, w = 2 * Math.PI * 50;
var potential = Fields.Linear(V(0, -B / 2), V(B / 2, 0), V(0, 0));     // curl of this is B along z
Func<double, double> flux = t => VectorCalculus.LineIntegral(potential, Loops.Rectangle(a, b, w * t));
double instant = 0.003;
Console.WriteLine($"-N dPhi/dt = {Induction.Emf(flux, instant, 1e-6, 20):0.000} V");
Console.WriteLine($"N B A w sin wt = {Machines.GeneratorEmf(20, B, a * b, w, instant):0.000} V");
Check(Math.Abs(Induction.Emf(flux, instant, 1e-6, 20) / Machines.GeneratorEmf(20, B, a * b, w, instant) - 1) < 1e-5, "generator");
```

```text
-N dPhi/dt = 30.499 V
N B A w sin wt = 30.499 V
```

## The motor

A small motor with example values: 24 V, 0.8 Ω, $k$ = 0.05 V s.

```ndsharp
double volts = 24, ohms = 0.8, k = 0.05;
foreach (var load in new[] { 0.0, 0.2, 0.5 })
{
    double speed = Machines.MotorSpeed(volts, ohms, k, load), current = Machines.MotorCurrent(volts, ohms, k, speed);
    Console.WriteLine($"load {load:0.0} N m: {speed * 60 / (2 * Math.PI):0} rpm, {current:0.0} A, efficiency {(load * speed) / (volts * Math.Max(current, 1e-12)):P0}");
}
Console.WriteLine($"stalled: {Machines.MotorCurrent(volts, ohms, k, 0):0} A, {Machines.MotorTorque(k, Machines.MotorCurrent(volts, ohms, k, 0)):0.0} N m");
```

```text
load 0.0 N m: 4584 rpm, 0.0 A, efficiency 0 %
load 0.2 N m: 3973 rpm, 4.0 A, efficiency 87 %
load 0.5 N m: 3056 rpm, 10.0 A, efficiency 67 %
stalled: 30 A, 1.5 N m
```

## The turning field

The components of the sum of the three coils over one period of 50 Hz.

```ndsharp
var ms = Linspace(0, 20, 300);
var field = ms.Select(t => Machines.ThreePhaseField(1.0, w, t / 1000)).ToArray();
NewFigure(8, 4);
Plot(ms, field.Select(f => f.X).ToArray(), "#2a78d6", 2, label: "B_x");
Plot(ms, field.Select(f => f.Y).ToArray(), "#eb6834", 2, label: "B_y");
Plot(ms, field.Select(f => f.Length).ToArray(), "#1b9e5a", 2, label: "|B|");
XLabel("t (ms)"); YLabel("field (in units of one coil)"); Legend("lower left");
ShowFigure();
Check(field.All(f => Math.Abs(f.Length - 1.5) < 1e-9), "constant size 3/2");
```

![Figure 1](lesson.cs_images/cell-010-1.png)

### Answer

The force on moving charges does both. A motor generates a back emf while it turns; drive it faster than $V/k$ and the current reverses: it charges the supply.

## Limits

Friction, iron losses, saturation and the inductance of the windings are left out. The no load speed and the stall current are the two ends of an ideal straight line.

## Exercises

1. Why does a motor draw a large current when it starts?
2. What is the emf of Faraday's disc of radius 0.2 m at 40 rad/s in 0.5 T?

### Solutions

1. It is not turning yet, so there is no back emf: $I=V/R$.
2. $B\omega R^2/2=0.4$ V.

## Summary

- Generator: $\mathcal E=NBA\omega\sin\omega t$.
- Motor: $V=IR+k\omega$, $\tau=kI$.
- Three phases make a turning field.
