# 10.6 The field tensor and the invariants

**Question.** If E and B mix when one changes frame, what stays the same?

**You need:** 10.4. **You get:** the field tensor and two invariants.

## The idea

$\vec E$ and $\vec B$ are six parts of one antisymmetric tensor $F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu$, which transforms as $F'=\Lambda F\Lambda^T$. Two combinations do not change:

$$E^2-c^2B^2, \qquad \vec E\cdot\vec B \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Tensor(E, B)`, `BoostTensor(F, β)`, `BoostFields` and `Invariants`.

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

A boost by the tensor and by the field formulas.

```ndsharp
var E = V(100, 200, -50);
var B = V(1e-7, -3e-7, 5e-7);
var (e, b) = Relativity.BoostFields(E, B, 0.6);
var F = Relativity.BoostTensor(Relativity.Tensor(E, B), 0.6);
Console.WriteLine($"E' = ({e.X:0.000}, {e.Y:0.000}, {e.Z:0.000}) V/m");
Console.WriteLine($"from the tensor: ({F[1, 0] * C0:0.000}, {F[2, 0] * C0:0.000}, {F[3, 0] * C0:0.000}) V/m");
Check(Math.Abs(F[2, 0] * C0 - e.Y) < 1e-9 && Math.Abs(F[2, 1] - b.Z) < 1e-15, "the same transformation");
```

```text
E' = (100.000, 137.578, -129.953) V/m
from the tensor: (100.000, 137.578, -129.953) V/m
```

## The invariants

```ndsharp
foreach (var beta in new[] { 0.0, 0.6, 0.99 })
{
    var (eb, bb) = Relativity.BoostFields(E, B, beta);
    var i = Relativity.Invariants(eb, bb);
    Console.WriteLine($"beta = {beta}: E^2 - c^2 B^2 = {i.Difference:0.000}, E.B = {i.Product:E4}");
    Check(Math.Abs(i.Difference / Relativity.Invariants(E, B).Difference - 1) < 1e-9, "invariant");
}
```

```text
beta = 0: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-005
beta = 0.6: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-005
beta = 0.99: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-005
```

### Answer

$E^2-c^2B^2$ and $\vec E\cdot\vec B$. A field that is purely electric in one frame can have a magnetic part in another, but never become purely magnetic.

## Limits

Both invariants vanish for a plane wave: every observer sees $E=cB$ and $E\perp B$.

## Exercises

1. If $\vec E\perp\vec B$ and $E<cB$, which frame is simplest?
2. How many independent components has $F^{\mu\nu}$?

### Solutions

1. One with no electric field, moving at $E/B$.
2. Six.

## Summary

- $E$ and $B$ form one tensor.
- Invariants: $E^2-c^2B^2$, $E\cdot B$.
