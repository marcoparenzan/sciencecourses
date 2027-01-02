# 7.9 Potentials and gauge freedom

**Question.** With fields that change in time, can E and B still come from potentials, and are these unique?

**You need:** 7.3, 5.5. **You get:** the potentials and gauge transformations.

## The idea

Two of Maxwell's equations are solved identically by

$$\vec B=\nabla\times\vec A, \qquad \vec E=-\nabla\phi-\partial_t\vec A \tag{1}$$

The change $\vec A\to\vec A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$ leaves both fields as they are. In the **Lorenz gauge**, $\nabla\cdot\vec A+\partial_t\phi/c^2=0$, each potential obeys a wave equation with its source.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Fields.PlaneWavePotentials(E0, k, g)` are the potentials of a plane wave in the gauge $\chi=g\sin(kx-\omega t)$; `Maxwell.FromPotentials` is (1).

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

Three very different pairs of potentials, one field.

```ndsharp
var at = V(0.3, 0.2);
double time = 1e-9, dx = 1e-5, dt = dx / C0;
var wave = Fields.PlaneWave(1.0, 2.0);
foreach (var g in new[] { 0.0, 1 / C0, 5 / C0 })
{
    var (phi, A) = Fields.PlaneWavePotentials(1.0, 2.0, g);
    var (e, b) = Maxwell.FromPotentials(phi, A, at, time, dx, dt);
    Console.WriteLine($"g c = {g * C0}: phi = {phi(at, time):0.000}, A_x = {A(at, time).X * C0:0.000} / c, E_y = {e.Y:0.00000}, c B_z = {b.Z * C0:0.00000}");
    Check((e - wave.E(at, time)).Length < 1e-4 && (b - wave.B(at, time)).Length * C0 < 1e-4, "same fields");
}
```

```text
g c = 0: phi = 0.000, A_x = 0.000 / c, E_y = 1.00000, c B_z = 1.00000
g c = 1: phi = 2.000, A_x = 2.000 / c, E_y = 1.00000, c B_z = 1.00000
g c = 5: phi = 10.000, A_x = 10.000 / c, E_y = 1.00000, c B_z = 1.00000
```

### Answer

Yes, by (1), and they are far from unique: a whole family related by an arbitrary function $\chi$ gives the same physics.

## Limits

Potentials are a tool: classically only $\vec E$ and $\vec B$ are measured. In quantum mechanics the circulation of $\vec A$ has effects of its own.

## Exercises

1. The Coulomb gauge condition?
2. Which gauge is invariant under Lorentz transformations?

### Solutions

1. $\nabla\cdot\vec A=0$.
2. The Lorenz gauge.

## Summary

- $\vec E=-\nabla\phi-\partial_t\vec A$, $\vec B=\nabla\times\vec A$.
- $\chi$ changes the potentials and not the fields.
