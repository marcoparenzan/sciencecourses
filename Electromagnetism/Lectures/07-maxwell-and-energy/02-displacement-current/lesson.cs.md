# 7.2 Maxwell's term: the displacement current

**Question.** Ampère's law round the wire of a charging capacitor gives two answers. Which is right?

**You need:** 2.4, 5.3, 7.1. **You get:** the Ampère-Maxwell law.

## The idea

A loop round the wire can be spanned by a flat disc, crossed by the current $I$, or by a bag that passes **between the plates**, crossed by no current. Ampère's law cannot give both. Maxwell added a term:

$$\oint_C\vec B\cdot d\vec l = \mu_0 I + \mu_0\varepsilon_0\frac{d}{dt}\int_S\vec E\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

Between the plates $E=Q/\varepsilon_0A$, so $\varepsilon_0\,d(EA)/dt = dQ/dt = I$: the **displacement current** equals the current in the wire. Taking the divergence of the local form gives the continuity equation (7.1).

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.DisplacementCurrent(E, surface, t, dt)` is $\varepsilon_0\,d/dt\int\vec E\cdot d\vec A$.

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

Round plates of radius 10 cm charged with a current of 1 A: $B$ at the distance $r$ from the axis, between the plates.

```ndsharp
double current = 1, R = 0.1;
var r = Linspace(0.001, 0.3, 150);
double Field(double s) => s < R ? Magnetostatics.WireField(current * s * s / (R * R), V(s, 0)).Y : Magnetostatics.WireField(current, V(s, 0)).Y;
NewFigure(8, 4);
Plot(r.Select(s => s * 100).ToArray(), r.Select(s => Field(s) * 1e6).ToArray(), "#2a78d6", 2, label: "between the plates");
Plot(r.Select(s => s * 100).ToArray(), r.Select(s => Magnetostatics.WireField(current, V(s, 0)).Y * 1e6).ToArray(), "#eb6834", 1.5, "--", "round the wire");
XLabel("distance from the axis (cm)"); YLabel("B (uT)"); YLim(0, 8); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The capacitor charges through a resistor: $Q(t)=Q_0(1-e^{-t/\tau})$, here $Q_0 = 1\,\mu$C and $\tau = 1\,\mu$s. The current in the wire and $\varepsilon_0 A\,dE/dt$ between the plates:

```ndsharp
double q0 = 1e-6, tau = 1e-6, A = Math.PI * R * R, dt = 1e-10;
Vector3<double> Gap(Vector3<double> p, double t) => V(0, 0, q0 * (1 - Math.Exp(-t / tau)) / (Eps0 * A));
var plate = Surfaces.Disc(V(0, 0), R);
foreach (var t in new[] { 0.5e-6, 1e-6, 2e-6 })
{
    double wire = q0 / tau * Math.Exp(-t / tau), displacement = Maxwell.DisplacementCurrent(Gap, plate, t, dt, 200);
    Console.WriteLine($"t = {t * 1e6} us: wire {wire:0.0000} A, between the plates {displacement:0.0000} A");
    Check(Math.Abs(wire - displacement) < 1e-4, "displacement current");
}
```

```text
t = 0.5 us: wire 0.6065 A, between the plates 0.6065 A
t = 1 us: wire 0.3679 A, between the plates 0.3679 A
t = 2 us: wire 0.1353 A, between the plates 0.1353 A
```

## Check

The two surfaces on the same loop of radius 15 cm: one crosses the wire, one crosses all the electric flux.

```ndsharp
double now = 1e-6;
double disc = Mu0 * q0 / tau * Math.Exp(-now / tau);
double bag = Mu0 * Maxwell.DisplacementCurrent(Gap, plate, now, dt, 200);
Console.WriteLine($"mu0 I = {disc * 1e9:0.00} nT m, through the gap = {bag * 1e9:0.00} nT m");
Check(Math.Abs(bag / disc - 1) < 1e-4, "the two surfaces agree");
```

```text
mu0 I = 462.29 nT m, through the gap = 462.27 nT m
```

### Answer

Both, once the changing electric flux is counted: through the disc it is the current, through the bag the displacement current, and they are equal. "Ampère–Maxwell" and "Maxwell–Ampère" are this one law. A changing $\vec E$ makes $\vec B$ as a changing $\vec B$ makes $\vec E$, and that gives waves (part 8).

## Limits

The formulas ignore the fringing field at the edge of the plates. The displacement "current" moves no charge.

## Exercises

1. $B$ at the edge of the plates for 1 A?
2. At high frequency, does current "pass through" a capacitor?

### Solutions

1. $\mu_0/2\pi\cdot 0.1 = 2\ \mu$T.
2. No charge crosses the gap, but the displacement current carries the circuit on.

## Summary

- Ampère–Maxwell: currents and changing electric fields make $\vec B$.
- It is what makes charge conservation consistent.
