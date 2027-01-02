# 8.8 Cavities and lines

**Question.** What happens to waves in a closed metal box, or on a cable with a load at the end?

**You need:** 8.7, 8.9. **You get:** resonant frequencies and the reflection coefficient.

## The idea

A box $a\times b\times d$ holds standing waves only at

$$f_{mnp}=\frac c2\sqrt{\left(\frac ma\right)^2+\left(\frac nb\right)^2+\left(\frac pd\right)^2} \tag{1}$$

A coaxial line, with two conductors, carries a TEM wave at every frequency with impedance $Z_0=\sqrt{L'/C'}$. A load $Z_L$ reflects the fraction $\Gamma=\dfrac{Z_L-Z_0}{Z_L+Z_0}$ of the amplitude.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waveguides.CavityFrequency`, `Impedance` and `Reflection`; `Capacitance.Coaxial` and `Induction.CoaxialInductance`.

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

## The cavity

A microwave oven, 30 × 30 × 25 cm (invented round sizes): the modes near its 2.45 GHz.

```ndsharp
var modes = new List<(double F, string Name)>();
for (int m = 0; m < 7; m++)
    for (int n = 0; n < 7; n++)
        for (int p = 0; p < 7; p++)
        {
            double f = Waveguides.CavityFrequency(m, n, p, 0.3, 0.3, 0.25);
            if ((m > 0 ? 1 : 0) + (n > 0 ? 1 : 0) + (p > 0 ? 1 : 0) >= 2 && Math.Abs(f - 2.45e9) < 0.1e9) modes.Add((f, $"({m},{n},{p})"));
        }
foreach (var (f, name) in modes.OrderBy(x => x.F).ThenBy(x => x.Name)) Console.WriteLine($"{name}: {f / 1e9:0.000} GHz");
```

```text
(1,4,2): 2.384 GHz
(4,1,2): 2.384 GHz
(1,3,3): 2.394 GHz
(3,1,3): 2.394 GHz
(3,3,2): 2.436 GHz
(0,1,4): 2.450 GHz
(1,0,4): 2.450 GHz
(3,4,0): 2.498 GHz
(4,3,0): 2.498 GHz
(1,1,4): 2.500 GHz
(2,4,2): 2.536 GHz
(4,2,2): 2.536 GHz
(2,3,3): 2.546 GHz
(3,2,3): 2.546 GHz
(1,5,0): 2.548 GHz
(5,1,0): 2.548 GHz
```

## The line

A cable with $b/a=3.5$ in air and different loads.

```ndsharp
double z0 = Waveguides.Impedance(Induction.CoaxialInductance(1.0, 3.5), Capacitance.Coaxial(1.0, 3.5));
Console.WriteLine($"Z0 = {z0:0.0} ohm");
foreach (var load in new[] { 0.0, 50, z0, 300, 1e12 })
{
    double g = Waveguides.Reflection(load, z0);
    Console.WriteLine($"load {load,8:G4} ohm: reflected amplitude {g:+0.000;-0.000;0.000}, power {g * g:0.000}");
}
```

```text
Z0 = 75.1 ohm
load        0 ohm: reflected amplitude -1.000, power 1.000
load       50 ohm: reflected amplitude -0.201, power 0.040
load    75.11 ohm: reflected amplitude 0.000, power 0.000
load      300 ohm: reflected amplitude +0.600, power 0.359
load    1E+12 ohm: reflected amplitude +1.000, power 1.000
```

### Answer

A box resonates at a discrete set of frequencies; a line reflects whatever its load does not match. A matched load takes everything.

## Limits

Lossless walls and conductors: real resonances have a width, given by the quality factor. The standing pattern is why an oven turns the food.

## Exercises

1. The lowest resonance of a cube of side 1 m?
2. What does a shorted line look like a quarter wavelength from the end?

### Solutions

1. $c\sqrt2/2=212$ MHz.
2. An open circuit.

## Summary

- A cavity: discrete $f_{mnp}$.
- A line: $Z_0$ and $\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$.
