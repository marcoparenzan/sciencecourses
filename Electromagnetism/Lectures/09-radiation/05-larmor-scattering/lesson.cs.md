# 9.5 Larmor, scattering and the atom that should collapse

**Question.** How much does any accelerating charge radiate?

**You need:** 9.1. **You get:** Larmor's formula, Thomson scattering and a classical paradox.

## The idea

A slowly moving charge with acceleration $a$ radiates

$$P=\frac{q^2a^2}{6\pi\varepsilon_0c^3} \tag{1}$$

An electron shaken by a light wave re-emits with the **Thomson cross section** $\sigma_T=\tfrac{8\pi}{3}r_e^2$, $r_e=e^2/4\pi\varepsilon_0mc^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.Larmor(q, a)` and `Radiation.ThomsonCrossSection()`.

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

A wave of intensity 1361 W/m² shakes a free electron: the scattered power from (1) with $a=eE/m$ (mean square).

```ndsharp
double I = 1361, E0 = Waves.Amplitude(I), a = Qe * E0 / Me / Math.Sqrt(2);
double scattered = Radiation.Larmor(Qe, a), sigmaT = Radiation.ThomsonCrossSection<double>();
Console.WriteLine($"scattered {scattered:E3} W, sigma = {scattered / I:E3} m2, Thomson {sigmaT:E3} m2");
Check(Math.Abs(scattered / I / sigmaT - 1) < 1e-6, "Thomson");
```

```text
scattered 9.054E-026 W, sigma = 6.652E-029 m2, Thomson 6.652E-029 m2
```

## The paradox

An electron circling a proton accelerates, so it should radiate and spiral in. The time, from the Bohr radius: $t=a_0^3/4r_e^2c$. A rough check: energy over power at the start.

```ndsharp
double a0 = 5.29e-11, re = K * Qe * Qe / (Me * C0 * C0);
double acceleration = K * Qe * Qe / (Me * a0 * a0);
double power = Radiation.Larmor(Qe, acceleration), energy = K * Qe * Qe / (2 * a0);
Console.WriteLine($"radiated power {power:E2} W, binding energy {energy:E2} J");
Console.WriteLine($"collapse time {Math.Pow(a0, 3) / (4 * re * re * C0):E2} s");
```

```text
radiated power 4.68E-008 W, binding energy 2.18E-018 J
collapse time 1.55E-011 s
```

### Answer

$P=q^2a^2/6\pi\varepsilon_0c^3$. Classically every atom would collapse in about $10^{-11}$ s: atoms exist, so this theory cannot be the whole story.

## Limits

Speeds much below $c$; at high speed the power grows as $\gamma^4$ or $\gamma^6$ (synchrotron radiation). Atoms need quantum mechanics.

## Exercises

1. Why do protons radiate far less than electrons for the same force?
2. What is $\sigma_T$ for a proton?

### Solutions

1. Their acceleration is about 1836 times smaller.
2. Smaller by $1836^2$.

## Summary

- Larmor: $P\propto q^2a^2$.
- Classical atoms are unstable: a limit of the theory.
