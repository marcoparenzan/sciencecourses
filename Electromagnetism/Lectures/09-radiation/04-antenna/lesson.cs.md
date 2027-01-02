# 9.4 The half-wave antenna

**Question.** Why do so many antennas measure half a wavelength, and what does a transmitter "see" at their terminals?

**You need:** 9.2. **You get:** the pattern and the radiation resistance, about 73 ohm.

## The idea

A wire half a wavelength long carries a standing current $I_0\cos kz$. Adding the fields of all its pieces, with their delays, gives the pattern

$$\frac{dP}{d\Omega}\propto\left[\frac{\cos\left(\frac\pi2\cos\theta\right)}{\sin\theta}\right]^2, \qquad P=\tfrac12R_{rad}I_0^2, \quad R_{rad}\approx73\ \Omega \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.HalfWavePattern`, `HalfWaveResistance` and `SolidAngleIntegral`.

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

The half-wave antenna is a little more directive than a short dipole.

```ndsharp
var th = Linspace(0, 2 * Math.PI, 361);
NewFigure(6, 6);
Plot(th.Select(a => Radiation.HalfWavePattern(a) * Math.Sin(a)).ToArray(), th.Select(a => Radiation.HalfWavePattern(a) * Math.Cos(a)).ToArray(), "#2a78d6", 2, label: "half wave");
Plot(th.Select(a => Math.Pow(Math.Sin(a), 3)).ToArray(), th.Select(a => Math.Pow(Math.Sin(a), 2) * Math.Cos(a)).ToArray(), "#eb6834", 2, "--", "short dipole");
AxisEqual(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Resistance, and the gain over an antenna radiating equally everywhere.

```ndsharp
double resistance = Radiation.HalfWaveResistance<double>();
double gain = 4 * Math.PI * Radiation.HalfWavePattern(Math.PI / 2) / Radiation.SolidAngleIntegral<double>(Radiation.HalfWavePattern);
Console.WriteLine($"radiation resistance {resistance:0.00} ohm, gain {gain:0.000}");
Console.WriteLine($"length at 100 MHz {Waves.Wavelength(100e6) / 2:0.00} m, current for 100 W {Math.Sqrt(200 / resistance):0.00} A");
Check(Math.Abs(resistance - 73.1) < 0.1 && Math.Abs(gain - 1.64) < 0.01, "half wave antenna");
```

```text
radiation resistance 73.08 ohm, gain 1.641
length at 100 MHz 1.50 m, current for 100 W 1.65 A
```

### Answer

At half a wavelength the antenna is resonant and looks like a resistance of about 73 Ω, which a 75 Ω cable feeds almost without reflection.

## Limits

A thin straight wire far from the ground, with an assumed sinusoidal current. The real length is a few per cent shorter.

## Exercises

1. A quarter-wave wire above a metal plane: resistance?
2. Why is a very short antenna inefficient?

### Solutions

1. About 36.5 Ω (an image completes it).
2. Its radiation resistance falls as $(l/\lambda)^2$, below the losses.

## Summary

- Pattern $[\cos(\tfrac\pi2\cos\theta)/\sin\theta]^2$.
- $R_{rad}\approx73\ \Omega$, gain 1.64.
