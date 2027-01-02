# 7.8 Momentum of the field and the stress tensor

**Question.** If fields carry energy, do they carry momentum and push on surfaces?

**You need:** 7.7. **You get:** Maxwell's stress tensor and radiation pressure.

## The idea

The field has momentum density $\vec g=\varepsilon_0\vec E\times\vec B=\vec S/c^2$. The force through a surface is given by the **stress tensor**

$$T_{ij}=\varepsilon_0\left(E_iE_j-\tfrac12\delta_{ij}E^2\right)+\frac1{\mu_0}\left(B_iB_j-\tfrac12\delta_{ij}B^2\right) \tag{1}$$

The force on everything inside a closed surface, in a static situation, is $\oint T\cdot d\vec A$. Along field lines there is tension, across them pressure.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.MomentumDensity`, `Stress`, `Traction(E, B, n)`; `Electrostatics.Force` to compare.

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

The force between two equal charges from the field alone: integrate $T\cdot\hat n$ over the plane halfway between them.

```ndsharp
var a = new PointCharge<double>(1e-6, V(-0.5, 0));
var b = new PointCharge<double>(1e-6, V(0.5, 0));
var E = Electrostatics.FieldOf(a, b);
double force = 0, h = 0.001;
for (double rho = h / 2; rho < 60; rho += h)
    force += FieldEnergy.Traction(E(V(0, rho)), V(0, 0), V(-1, 0)).X * 2 * Math.PI * rho * h;
var coulomb = Electrostatics.Force(b, a).X;
Console.WriteLine($"through the plane {force * 1000:0.000} mN, Coulomb {coulomb * 1000:0.000} mN");
Check(Math.Abs(force / coulomb - 1) < 1e-3, "stress");
```

```text
through the plane 8.986 mN, Coulomb 8.988 mN
```

## Light pushes

For a plane wave on a black surface the traction is the momentum arriving per second, $I/c$.

```ndsharp
double E0 = Waves.Amplitude(1361.0);
var e = V(0, E0); var bb = V(0, 0, E0 / C0);
var push = FieldEnergy.Traction(e, bb, V(-1, 0));
var g = FieldEnergy.MomentumDensity(e, bb);
Console.WriteLine($"traction {push.X * 1e6:0.000} uPa, c g = {g.X * C0 * 1e6:0.000} uPa (peak values)");
Check(Math.Abs(push.X - g.X * C0) < 1e-12, "momentum flux");
```

```text
traction 9.080 uPa, c g = 9.080 uPa (peak values)
```

### Answer

Yes. The field carries momentum $\vec S/c^2$ per unit volume and stresses $T_{ij}$; with them Newton's third law holds again for moving charges.

## Limits

In matter the split of momentum between field and material is subtle. The stress is a bookkeeping of forces on charges: it needs the charges to act on.

## Exercises

1. The electrostatic pressure on a charged conductor?
2. Is there field momentum in static crossed $E$ and $B$?

### Solutions

1. $\sigma^2/2\varepsilon_0=\varepsilon_0E^2/2$, outwards.
2. Yes, although nothing moves: it is balanced by hidden momentum in the sources.

## Summary

- $\vec g=\varepsilon_0\vec E\times\vec B$.
- Forces can be computed from the field on a surface, with $T_{ij}$.
