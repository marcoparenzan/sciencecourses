# 4.4 Ohm's law at a point

**Question.** Why is the current in a metal proportional to the field, and not ever increasing?

**You need:** 7.4. **You get:** the conductivity from a model of collisions.

## The idea

$$\vec J = \sigma\vec E \tag{1}$$

A **property of materials**, not a law of the fields. The Drude model: electrons accelerate in the field, collide after a mean time $\tau$ and start again with a random velocity. The average velocity they gain is $\vec v_d = q\vec E\tau/m$, so

$$\sigma = \frac{nq^2\tau}{m} \tag{2}$$

with $n$ electrons per m³. For a wire of length $l$ and section $A$, (1) becomes $V = RI$ with $R = l/\sigma A$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.Conductivity` is (2), `CollisionTime` its inverse, `DriftSpeed` and `Resistance` the last two quantities.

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

One electron, made-up units: it speeds up between collisions, and each collision resets it. Collision times are drawn from a fixed sequence, so both languages see the same ones.

```ndsharp
static double Next(ref long seed) { seed = seed * 16807 % 2147483647; return seed / 2147483647.0; }
long seed = 7;
var times = new List<double> { 0 };
var speeds = new List<double> { 0 };
double now = 0;
for (int i = 0; i < 25; i++)
{
    double free = -Math.Log(Next(ref seed));
    now += free;
    times.Add(now); speeds.Add(free);
    times.Add(now); speeds.Add(0);
}
NewFigure(9, 4.5);
Plot(times.ToArray(), speeds.ToArray(), "#2a78d6", 1.5);
Plot([0, now], [1, 1], "#eb6834", 2, "--", "a tau");
XLabel("time / tau"); YLabel("velocity gained"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Looking at a random instant, the time since the last collision has mean $\tau$. Average over 100000 electrons, each with a thermal velocity a hundred times larger than the drift, which averages out.

```ndsharp
int n = 100000;
double sum = 0;
for (int i = 0; i < n; i++)
{
    double since = -Math.Log(1 - (i + 0.5) / n);          // time since the last collision, in tau
    double thermal = 2 * ((i * 0.6180339887498949) % 1) - 1;
    sum += thermal + 0.01 * since;
}
Console.WriteLine($"mean velocity {sum / n:0.00000}, a tau = 0.01000");
```

```text
mean velocity 0.01000, a tau = 0.01000
```

## Check

Copper: $n = 8.5\times10^{28}$ m⁻³, $\sigma = 5.96\times10^7$ S/m. The collision time from (2), and the drift speed at 1 A in 1 mm².

```ndsharp
double density = 8.5e28, sigma = 5.96e7;
double tau = Conduction.CollisionTime(sigma, density, Qe, Me);
double drift = Conduction.DriftSpeed(1.0 / 1e-6, density, Qe);
Console.WriteLine($"tau = {tau:E2} s, drift {drift * 1000:0.000} mm/s, 1 m of wire: {Conduction.Resistance(1.0, 1e-6, sigma) * 1000:0.00} mohm");
Check(tau > 2e-14 && tau < 3e-14, "tau about 25 fs");
```

```text
tau = 2.49E-014 s, drift 0.073 mm/s, 1 m of wire: 16.78 mohm
```

### Answer

Collisions take away what the field gives: on average an electron keeps the acceleration of one free time, $a\tau$, so the current is proportional to the field. The drift is less than a tenth of a millimetre per second; the signal is fast because the **field** travels along the wire, not the electrons.

## Limits

The model gives the right form, not the right $\tau$ or its temperature dependence, which need quantum theory. Diodes, gases and superconductors do not obey (1).

## Exercises

1. Resistance of 10 m of copper, 2.5 mm²?
2. What happens to $\sigma$ if collisions become twice as frequent?

### Solutions

1. $10/(5.96\times10^7\cdot 2.5\times10^{-6}) \approx 67$ mΩ.
2. It halves.

## Summary

- $\vec J=\sigma\vec E$ is a material property.
- $\sigma = nq^2\tau/m$; drift speeds are tiny.
