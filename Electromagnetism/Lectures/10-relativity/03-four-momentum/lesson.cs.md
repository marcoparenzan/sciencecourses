# 10.3 Energy and momentum as one

**Question.** What replaces Newton when speeds approach c?

**You need:** 10.1. **You get:** the four-momentum and E = mc².

## The idea

$p^\mu=(E/c,\vec p)=(\gamma mc,\gamma m\vec v)$ transforms like $(ct,\vec r)$. Its square is the same in every frame:

$$E^2=(pc)^2+(mc^2)^2 \tag{1}$$

At rest $E=mc^2$; the kinetic energy is $(\gamma-1)mc^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Momentum(mass, β)` is the four-momentum; `Boost` transforms it.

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

An electron.

```ndsharp
double rest = Me * C0 * C0 / Qe;
Console.WriteLine($"rest energy {rest / 1000:0.0} keV");
foreach (var beta in new[] { 0.01, 0.5, 0.99 })
{
    var p = Relativity.Momentum(Me, beta);
    double kinetic = (p.T0 * C0 / Qe) - rest, newton = 0.5 * Me * beta * beta * C0 * C0 / Qe;
    Console.WriteLine($"beta = {beta}: kinetic {kinetic / 1000:0.000} keV, Newton {newton / 1000:0.000} keV");
    Check(Math.Abs(p.Square / Math.Pow(Me * C0, 2) - 1) < 1e-9, "invariant mass");
}
```

```text
rest energy 511.0 keV
beta = 0.01: kinetic 0.026 keV, Newton 0.026 keV
beta = 0.5: kinetic 79.052 keV, Newton 63.875 keV
beta = 0.99: kinetic 3111.377 keV, Newton 250.415 keV
```

Boost the momentum into the rest frame of the particle: only energy is left.

```ndsharp
var at = Relativity.Boost(Relativity.Momentum(Me, 0.8), 0.8);
Console.WriteLine($"p_x in the rest frame {Math.Abs(at.X / (Me * C0)):0.000000} m c, energy / m c^2 = {at.T0 / (Me * C0):0.000000}");
```

```text
p_x in the rest frame 0.000000 m c, energy / m c^2 = 1.000000
```

### Answer

Momentum $\gamma mv$ and energy $\gamma mc^2$, parts of one four-vector. Newton is the first term of their expansion.

## Limits

A particle by itself. In collisions the total four-momentum is conserved, including that of the fields.

## Exercises

1. The energy of a photon with momentum $p$?
2. Why can nothing with mass reach $c$?

### Solutions

1. $pc$.
2. It would need infinite energy.

## Summary

- $(E/c,\vec p)$ transforms like $(ct,\vec r)$.
- $E^2=(pc)^2+(mc^2)^2$.
