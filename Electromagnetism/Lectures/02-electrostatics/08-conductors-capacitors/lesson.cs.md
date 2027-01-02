# 2.8 Conductors and capacitance

**Question.** What does a piece of metal do to a field, and how much charge does a pair of conductors hold per volt?

**You need:** 2.3, 2.5. **You get:** the rules of conductors and the capacitance of four shapes.

## The idea

In a conductor charges move until nothing pushes them. At rest therefore: $\vec E=0$ inside, the whole conductor is at one potential, the net charge sits on the surface, and just outside $E=\sigma/\varepsilon_0$, along the normal.

Two conductors with charges $\pm Q$ differ in potential by $V$ proportional to $Q$. The ratio is the **capacitance**:

$$C=\frac{Q}{V}, \qquad W=\tfrac12 CV^2 \tag{1}$$

Plates: $\varepsilon_0A/d$. Concentric spheres: $4\pi\varepsilon_0\,ab/(b-a)$. Coaxial cylinders, per metre: $2\pi\varepsilon_0/\ln(b/a)$. Two wires, per metre: $\pi\varepsilon_0/\mathrm{arccosh}(d/2a)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Capacitance.ParallelPlates`, `Spheres`, `IsolatedSphere`, `Coaxial`, `TwinWire`.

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
Console.WriteLine($"plates 20 cm x 20 cm, 1 mm : {Capacitance.ParallelPlates(0.04, 1e-3, 1) * 1e12:0.0} pF");
Console.WriteLine($"spheres 10 and 11 cm       : {Capacitance.Spheres(0.10, 0.11) * 1e12:0.0} pF");
Console.WriteLine($"the Earth alone            : {Capacitance.IsolatedSphere(6.371e6) * 1e6:0.0} uF");
Console.WriteLine($"coaxial cable, b/a = 3     : {Capacitance.Coaxial(1.0, 3.0) * 1e12:0.0} pF/m");
Console.WriteLine($"twin wire, d/a = 10        : {Capacitance.TwinWire(1.0, 10.0) * 1e12:0.0} pF/m");
```

```text
plates 20 cm x 20 cm, 1 mm : 354.2 pF
spheres 10 and 11 cm       : 122.4 pF
the Earth alone            : 708.9 uF
coaxial cable, b/a = 3     : 50.6 pF/m
twin wire, d/a = 10        : 12.1 pF/m
```

## Check

For the spheres, integrate the field $Q/4\pi\varepsilon_0r^2$ from $a$ to $b$ to get $V$, then divide.

```ndsharp
double charge = 1e-9, a = 0.10, b = 0.11;
var E = Electrostatics.FieldOf(new PointCharge<double>(charge, V(0, 0)));
double volts = VectorCalculus.LineIntegral(E, Curves.Segment(V(a, 0), V(b, 0)));
Console.WriteLine($"V = {volts:0.000} V, Q / V = {charge / volts * 1e12:0.000} pF");
Check(Math.Abs(charge / volts / Capacitance.Spheres(a, b) - 1) < 1e-6, "C of two spheres");
```

```text
V = 8.171 V, Q / V = 122.392 pF
```

### Answer

A conductor removes the field from its inside and fixes its surface at one potential. Capacitance is geometry times $\varepsilon_0$: size over gap.

## Limits

The plate formula ignores the fringing field at the edges (3.7). At high frequency the charges do not have time to reach equilibrium (8.5).

## Exercises

1. How does $C$ of plates change if the gap is doubled?
2. A hollow conductor with no charge inside: what is the field in the cavity?

### Solutions

1. It halves.
2. Zero: the cavity is shielded.

## Summary

- In a conductor at rest: $E=0$, one potential, charge on the surface.
- $C=Q/V$ depends only on the geometry (and the insulator).
