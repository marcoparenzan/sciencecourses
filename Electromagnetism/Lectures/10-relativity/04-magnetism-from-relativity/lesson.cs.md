# 10.4 Magnetism is electricity seen in motion

**Question.** A charge moves beside a wire and is pushed by the magnetic field. In the frame of the charge it is at rest: what pushes it?

**You need:** 10.1, 5.3. **You get:** the magnetic force as an effect of length contraction.

## The idea

A neutral wire: fixed positive charges $\lambda$ and electrons $-\lambda$ drifting at $u$. In the frame of a charge moving at $v$ along the wire the two lines contract differently, and the wire becomes **charged**:

$$\lambda'=\gamma_v\,\lambda\,\frac{uv}{c^2} \tag{1}$$

(for electrons drifting opposite to $v$). The electric force of $\lambda'$ is the magnetic force $qv\mu_0I/2\pi r$ of the first frame, times $\gamma_v$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.BoostFields(E, B, β)` transforms the fields; `Magnetostatics.WireField` and `Electrostatics.LineField` give them.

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

The field of a wire with 10 A, seen at 1 cm by a charge moving at different speeds.

```ndsharp
// The wire lies along x, the direction of motion: beside it, B points along z.
var B = V(0, 0, Magnetostatics.WireField(10.0, V(0.01, 0)).Length);
Console.WriteLine($"in the wire's frame: B = {B.Length * 1e3:0.000} mT, E = 0");
foreach (var beta in new[] { 1e-6, 0.5 })
{
    var (e, b) = Relativity.BoostFields(V(0, 0), B, beta);
    double magnetic = (Cross(V(beta * C0, 0), B)).Length;
    Console.WriteLine($"beta = {beta}: E' = {e.Length:0.000E+0} V/m, gamma v B = {Relativity.Gamma(beta) * magnetic:0.000E+0} V/m");
    Check(Math.Abs(e.Length / (Relativity.Gamma(beta) * magnetic) - 1) < 1e-12, "force in the two frames");
}
```

```text
in the wire's frame: B = 0.200 mT, E = 0
beta = 1E-06: E' = 5.996E-2 V/m, gamma v B = 5.996E-2 V/m
beta = 0.5: E' = 3.462E+4 V/m, gamma v B = 3.462E+4 V/m
```

## The charge on the wire

A drift speed of 0.1 mm/s is enough.

```ndsharp
double u = 1e-4, v = 1e5, lambda = 10 / u, gamma = Relativity.Gamma(v / C0);
double charged = gamma * lambda * u * v / (C0 * C0);
double field = Electrostatics.LineField(charged, 0.01);
Console.WriteLine($"lambda' = {charged:E3} C/m, its field {field:0.000} V/m, gamma v B = {gamma * v * Mu0 * 10 / (2 * Math.PI * 0.01):0.000} V/m");
Check(Math.Abs(field / (gamma * v * Mu0 * 10 / (2 * Math.PI * 0.01)) - 1) < 1e-9, "length contraction");
```

```text
lambda' = 1.113E-011 C/m, its field 20.000 V/m, gamma v B = 20.000 V/m
```

### Answer

An electric field. In the moving frame the wire carries a net charge, because positive and negative lines contract by different amounts.

## Limits

This derives the force for one situation; magnetism as a whole needs the transformation of all the fields (10.6). Electric and magnetic parts are frame dependent, their effects are not.

## Exercises

1. How can so slow a drift give a measurable force?
2. What if the charge moves with the electrons?

### Solutions

1. The charges in the wire are enormous and cancel exactly at rest.
2. The force is the same law: attraction between parallel currents.

## Summary

- A magnetic force in one frame is electric in another.
- A neutral current-carrying wire is charged for a moving observer.
