# 8.5 Waves in conductors: the skin depth

**Question.** How deep does a radio wave get into a metal, or into the sea?

**You need:** 8.2, 4.4. **You get:** attenuation, skin depth and why metals shine.

## The idea

In a conductor $\vec J=\sigma\vec E$ adds a damping term to the wave equation:

$$\nabla^2\vec E=\mu\varepsilon\,\partial_t^2\vec E+\mu\sigma\,\partial_t\vec E \tag{1}$$

The wave decays as $e^{-z/\delta}$. In a good conductor $\delta\simeq\sqrt{2/\mu\sigma\omega}$. Almost all the power is reflected.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.SkinDepth(f, σ, εr)` is exact for any $\sigma$; `Waves.ConductorReflectivity(f, σ)` is the reflected fraction at normal incidence.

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
foreach (var f in new[] { 50.0, 1e6, 1e9 })
    Console.WriteLine($"copper    {f,8:E0} Hz: delta = {Waves.SkinDepth(f, 5.96e7, 1.0) * 1000:0.0000} mm, reflects {Waves.ConductorReflectivity(f, 5.96e7):0.000000}");
foreach (var f in new[] { 100.0, 1e4, 1e9 })
    Console.WriteLine($"sea water {f,8:E0} Hz: delta = {Waves.SkinDepth(f, 4.0, 80.0):0.000} m");
```

```text
copper      5E+001 Hz: delta = 9.2196 mm, reflects 1.000000
copper      1E+006 Hz: delta = 0.0652 mm, reflects 0.999997
copper      1E+009 Hz: delta = 0.0021 mm, reflects 0.999914
sea water   1E+002 Hz: delta = 25.165 m
sea water   1E+004 Hz: delta = 2.516 m
sea water   1E+009 Hz: delta = 0.013 m
```

## Check

The exact depth against $\sqrt{2/\mu_0\sigma\omega}$ in copper.

```ndsharp
double w = 2 * Math.PI * 1e6, approx = Math.Sqrt(2 / (Mu0 * 5.96e7 * w)), exact = Waves.SkinDepth(1e6, 5.96e7, 1.0);
Console.WriteLine($"exact {exact * 1e6:0.000} um, good conductor formula {approx * 1e6:0.000} um");
Check(Math.Abs(exact / approx - 1) < 1e-6, "good conductor");
```

```text
exact 65.192 um, good conductor formula 65.192 um
```

### Answer

Micrometres into copper at radio frequencies, metres into the sea at kilohertz. Low frequencies go deeper: submarines listen on them.

## Limits

Ohm's law with a constant $\sigma$ holds up to the infrared. The same effect pushes alternating current to the surface of wires and raises their resistance.

## Exercises

1. By how much does the field fall after $3\delta$?
2. Why is a 1 mm copper box a good shield at 1 MHz?

### Solutions

1. To $e^{-3}\approx5\%$.
2. It is about 15 skin depths thick.

## Summary

- $\delta\simeq\sqrt{2/\mu\sigma\omega}$.
- Good conductors reflect almost everything.
