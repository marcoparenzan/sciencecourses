# 4.1 Dielectrics: polarisation and bound charge

**Question.** Why does an insulator between the plates of a capacitor let them hold more charge?

**You need:** 2.8, 2.6. **You get:** the fields P and D, and where the bound charge sits.

## The idea

An insulator has no free charges, but its molecules can stretch or turn into small dipoles. The dipole moment per unit volume is the **polarisation** $\vec P$. It acts like a charge density $\rho_b=-\nabla\cdot\vec P$ inside and $\sigma_b=\vec P\cdot\hat n$ on the surface. Gauss's law, written with the free charge only:

$$\vec D=\varepsilon_0\vec E+\vec P, \qquad \nabla\cdot\vec D=\rho_f \tag{1}$$

In a linear material $\vec P=\varepsilon_0(\varepsilon_r-1)\vec E$. From the molecules: **Clausius–Mossotti**, $\dfrac{\varepsilon_r-1}{\varepsilon_r+2}=\dfrac{n\alpha}{3\varepsilon_0}$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.Polarisation`, `Displacement`, `BoundCharge` and `ClausiusMossotti`.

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

A capacitor with free charge $\pm\sigma_f$ on the plates, filled with a material of $\varepsilon_r=4$.

```ndsharp
double sigma = 1e-6, er = 4;
var E = V(sigma / (er * Eps0), 0);
var P = Dielectrics.Polarisation(E, er);
var D = Dielectrics.Displacement(E, er);
double bound = Dielectrics.BoundCharge(P, V(-1, 0));
Console.WriteLine($"E = {E.X:0} V/m (empty: {sigma / Eps0:0} V/m)");
Console.WriteLine($"D = {D.X * 1e6:0.000} uC/m2, P = {P.X * 1e6:0.000} uC/m2, bound charge on the face by the + plate {bound * 1e6:0.000} uC/m2");
```

```text
E = 28235 V/m (empty: 112941 V/m)
D = 1.000 uC/m2, P = 0.750 uC/m2, bound charge on the face by the + plate -0.750 uC/m2
```

## Check

The field is that of the free **and** bound charge together: $\varepsilon_0E=\sigma_f+\sigma_b$, and $D=\sigma_f$.

```ndsharp
Console.WriteLine($"eps0 E = {Eps0 * E.X * 1e6:0.000} uC/m2, sigma_f + sigma_b = {(sigma + bound) * 1e6:0.000} uC/m2");
Check(Math.Abs(Eps0 * E.X - sigma - bound) < 1e-15 && Math.Abs(D.X - sigma) < 1e-15, "bound charge");
```

```text
eps0 E = 0.250 uC/m2, sigma_f + sigma_b = 0.250 uC/m2
```

## From molecules to $\varepsilon_r$

An invented gas with polarisability $\alpha=2\times10^{-40}$ C m²/V, at growing density. At low density $\varepsilon_r-1=n\alpha/\varepsilon_0$.

```ndsharp
double alpha = 2e-40;
foreach (var n in new[] { 2.5e25, 2.5e27, 2.5e28 })
    Console.WriteLine($"n = {n:E1}: Clausius-Mossotti {Dielectrics.ClausiusMossotti(n, alpha):0.00000}, dilute {1 + n * alpha / Eps0:0.00000}");
```

```text
n = 2.5E+025: Clausius-Mossotti 1.00056, dilute 1.00056
n = 2.5E+027: Clausius-Mossotti 1.05755, dilute 1.05647
n = 2.5E+028: Clausius-Mossotti 1.69565, dilute 1.56470
```

### Answer

The material's dipoles leave a bound charge on its faces that cancels part of the field of the plates. For the same charge the voltage is $\varepsilon_r$ times smaller: $C$ grows by $\varepsilon_r$.

## Limits

Linear, isotropic materials at low frequency. In crystals $\varepsilon$ is a tensor; ferroelectrics remember; strong fields break the insulator down.

## Exercises

1. How much energy density is there in the dielectric?
2. What is $\rho_b$ for a uniform $\vec P$?

### Solutions

1. $\tfrac12\vec D\cdot\vec E=\varepsilon_r\varepsilon_0E^2/2$.
2. Zero inside: only surface charge.

## Summary

- $\vec D=\varepsilon_0\vec E+\vec P$ has the free charge as its source.
- Bound charge: $-\nabla\cdot\vec P$ inside, $\vec P\cdot\hat n$ on faces.
