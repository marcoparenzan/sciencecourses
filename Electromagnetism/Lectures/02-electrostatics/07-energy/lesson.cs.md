# 2.7 The energy of a set of charges

**Question.** How much work does it take to assemble charges, and where is it kept?

**You need:** 2.5. **You get:** two formulas for the same energy.

## The idea

Bring the charges one by one from far away. Each is pushed against the potential of those already there:

$$W = \sum_{i<j}\frac{q_iq_j}{4\pi\varepsilon_0 r_{ij}} = \frac12\sum_i q_iV_i \tag{1}$$

The same energy can be written with the field alone, as if it were stored in space with density $u=\varepsilon_0E^2/2$:

$$W = \frac{\varepsilon_0}{2}\int E^2\,dV \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Energy(charges)` is (1); `FieldEnergy.Density(E, B)` is the integrand of (2); `Electrostatics.BallField` gives a field to integrate.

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

Three charges of 1 µC on a triangle of side 10 cm.

```ndsharp
PointCharge<double>[] three = [new(1e-6, V(0, 0)), new(1e-6, V(0.1, 0)), new(1e-6, V(0.05, 0.1 * Math.Sqrt(3) / 2))];
double W = Electrostatics.Energy<double>(three);
Console.WriteLine($"W = {W:0.0000} J, three pairs of {K * 1e-12 / 0.1:0.0000} J");
Check(Math.Abs(W - 3 * K * 1e-12 / 0.1) < 1e-9, "three pairs");
```

```text
W = 0.2696 J, three pairs of 0.0899 J
```

## The energy in the field

A uniformly charged ball, $Q=1$ µC and $R=10$ cm. The work to build it is $W=\tfrac35 Q^2/4\pi\varepsilon_0R$. Integrate (2) in shells up to a large radius and add the tail $Q^2/8\pi\varepsilon_0R_{max}$.

```ndsharp
double Q = 1e-6, R = 0.1, far = 5, field = 0, inside = 0, h = far / 50000;
for (int i = 0; i < 50000; i++)
{
    double x = (i + 0.5) * h, shell = FieldEnergy.Density(V(Electrostatics.BallField(Q, R, x), 0), V(0, 0)) * 4 * Math.PI * x * x * h;
    field += shell;
    if (x < R) inside += shell;
}
field += K * Q * Q / (2 * far);
Console.WriteLine($"from the field {field:0.00000} J, 3/5 k Q^2 / R = {0.6 * K * Q * Q / R:0.00000} J");
Console.WriteLine($"fraction inside the ball {inside / field:0.000}");
Check(Math.Abs(field / (0.6 * K * Q * Q / R) - 1) < 1e-3, "energy in the field");
```

```text
from the field 0.05393 J, 3/5 k Q^2 / R = 0.05393 J
fraction inside the ball 0.167
```

### Answer

The work is (1). It can be booked on the charges, $\tfrac12 qV$, or in the field, $\varepsilon_0E^2/2$ per unit volume: most of the energy of the charged ball is **outside** it.

## Limits

Formula (2) applied to a point charge diverges: it counts the energy of making the charge itself, which (1) leaves out. For static charges one cannot tell where the energy "is"; waves (7.7) give the field picture its meaning.

## Exercises

1. What is $W$ for two opposite charges?
2. How does the energy of the ball change if $R$ is halved?

### Solutions

1. Negative: $-q^2/4\pi\varepsilon_0 d$.
2. It doubles.

## Summary

- $W=\tfrac12\sum q_iV_i$ or $\tfrac{\varepsilon_0}{2}\int E^2dV$.
- The field carries energy density $\varepsilon_0E^2/2$.
