# 8.9 From fields to circuits

**Question.** Circuit theory never mentions E and B. When is that allowed?

**You need:** 7.1, 6.2, 7.6, 7.7. **You get:** the condition for lumped circuits, and the impedance of a cable.

## The idea

Kirchhoff's laws are Maxwell's equations with two assumptions:

- **KCL** is continuity (7.1) with no charge piling up at the nodes;
- **KVL** is $\oint\vec E\cdot d\vec l = 0$, true if no changing flux crosses the loops of the circuit;

and the changing fields are kept **inside** the components: $\vec E$ in capacitors, $\vec B$ in inductors. All this needs the circuit to be much smaller than the wavelength, $\lambda = c/f$. A useful rule: size below $\lambda/10$.

Beyond it, a cable has capacitance and inductance per metre, and behaves as a **transmission line** with

$$Z_0 = \sqrt{L'/C'},\qquad v = 1/\sqrt{L'C'} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Wavelength`, `Capacitance.Coaxial`, `Induction.CoaxialInductance`, `Waveguides.Impedance` and `Waves.Speed`.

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

The largest size that can be treated as lumped, against the frequency.

```ndsharp
var decades = Linspace(1, 10, 91);
NewFigure(8, 4);
Plot(decades, decades.Select(d => Math.Log10(Waves.Wavelength(Math.Pow(10, d)) / 10)).ToArray(), "#2a78d6", 2);
XLabel("log10 of the frequency (Hz)"); YLabel("log10 of lambda / 10 (m)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The phase difference between the ends of 10 cm of wire.

```ndsharp
foreach (var f in new[] { 50.0, 1e6, 100e6, 2.4e9 })
    Console.WriteLine($"f = {f,10:E1} Hz: lambda = {Waves.Wavelength(f),12:0.000} m, phase along 10 cm = {360 * 0.1 / Waves.Wavelength(f),8:0.000} degrees");
```

```text
f =   5.0E+001 Hz: lambda =  5995849.160 m, phase along 10 cm =    0.000 degrees
f =   1.0E+006 Hz: lambda =      299.792 m, phase along 10 cm =    0.120 degrees
f =   1.0E+008 Hz: lambda =        2.998 m, phase along 10 cm =   12.008 degrees
f =   2.4E+009 Hz: lambda =        0.125 m, phase along 10 cm =  288.199 degrees
```

## Check

The coaxial cable of 7.6 in air, outer over inner radius $b/a = 3$.

```ndsharp
double cap = Capacitance.Coaxial(1.0, 3.0), ind = Induction.CoaxialInductance(1.0, 3.0);
double z0 = Waveguides.Impedance(ind, cap);
Console.WriteLine($"C' = {cap * 1e12:0.00} pF/m, L' = {ind * 1e9:0.00} nH/m");
Console.WriteLine($"Z0 = {z0:0.00} ohm, v = {Waves.Speed(ind, cap) / C0:0.000000} c");
Check(Math.Abs(z0 - 59.96 * Math.Log(3)) < 0.05, "Z0");
```

```text
C' = 50.64 pF/m, L' = 219.72 nH/m
Z0 = 65.87 ohm, v = 1.000000 c
```

### Answer

When the circuit is small compared with the wavelength: then every part sees the same instant, and voltages and currents are enough. At mains frequency the wavelength is 6000 km, so a building is small; at 2.4 GHz a few centimetres already need the fields, or at least the transmission line. The signal in a cable travels at the speed of light of its insulator: it is the field that moves.

## Limits

The $\lambda/10$ rule is a convention; what is acceptable depends on the accuracy wanted. Real circuits also radiate and couple through stray capacitance and inductance.

## Exercises

1. Is a 30 cm board lumped at 1 MHz? At 1 GHz?
2. What changes in the coax if it is filled with $\varepsilon_r = 2.25$?

### Solutions

1. Yes ($\lambda = 300$ m); no ($\lambda = 30$ cm).
2. $C'$ grows by 2.25, $Z_0$ and $v$ fall by 1.5.

## Summary

- Circuit laws are the slow limit of Maxwell's equations.
- Size below $\lambda/10$, otherwise think of waves.
