# 8.6 Waves in a plasma

**Question.** Why do some radio waves bounce off the upper atmosphere while others go through to satellites?

**You need:** 8.2. **You get:** the plasma frequency and dispersion.

## The idea

Free electrons with no collisions follow the field. Their current changes the dispersion relation to

$$\omega^2=\omega_p^2+c^2k^2, \qquad \omega_p=\sqrt{\frac{ne^2}{\varepsilon_0m}} \tag{1}$$

Below the **plasma frequency** $\omega_p$ there is no travelling wave: total reflection. Above it the phase speed exceeds $c$ and the group speed, which carries the signal, is below $c$, with $v_pv_g=c^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.PlasmaFrequency(n)` and `Waves.PlasmaSpeeds(ω, ωp)`.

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

A daytime ionosphere with an electron density of $10^{12}$ m⁻³ (a typical value).

```ndsharp
double wp = Waves.PlasmaFrequency(1e12);
Console.WriteLine($"plasma frequency {wp / (2 * Math.PI) / 1e6:0.00} MHz");
foreach (var f in new[] { 10e6, 30e6, 1.5e9 })
{
    var speeds = Waves.PlasmaSpeeds(2 * Math.PI * f, wp);
    Console.WriteLine($"{f / 1e6,6} MHz: phase {speeds.Phase / C0:0.00000} c, group {speeds.Group / C0:0.00000} c");
    Check(Math.Abs(speeds.Phase * speeds.Group / (C0 * C0) - 1) < 1e-12, "vp vg = c^2");
}
```

```text
plasma frequency 8.98 MHz
    10 MHz: phase 2.27134 c, group 0.44027 c
    30 MHz: phase 1.04804 c, group 0.95416 c
  1500 MHz: phase 1.00002 c, group 0.99998 c
```

## The picture

```ndsharp
var ratio = Linspace(1.001, 3, 200);
NewFigure(8, 4);
Plot(ratio, ratio.Select(x => Waves.PlasmaSpeeds(x * wp, wp).Phase / C0).ToArray(), "#2a78d6", 2, label: "phase");
Plot(ratio, ratio.Select(x => Waves.PlasmaSpeeds(x * wp, wp).Group / C0).ToArray(), "#eb6834", 2, label: "group");
XLabel("omega / omega_p"); YLabel("speed / c"); YLim(0, 4); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-008-1.png)

### Answer

Below about 9 MHz the ionosphere is a mirror, so short waves can follow the curve of the Earth; satellite links use much higher frequencies and pass, slightly delayed.

## Limits

No collisions and no magnetic field: the real ionosphere has both, and layers of different density. Oblique paths reflect at higher frequencies.

## Exercises

1. Why does a metal reflect visible light but transmit ultraviolet?
2. The delay of a GPS signal depends on frequency: what use is that?

### Solutions

1. Its plasma frequency is in the ultraviolet.
2. With two frequencies the delay can be measured and removed.

## Summary

- $\omega^2=\omega_p^2+c^2k^2$.
- Reflection below $\omega_p$; $v_pv_g=c^2$ above.
