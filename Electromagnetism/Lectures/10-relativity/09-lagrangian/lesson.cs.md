# 10.9 The Lagrangian of a charge and of the field

**Question.** Can all of the motion of a charge be said with one function?

**You need:** 7.9, 10.8. **You get:** the action, the canonical momentum and the field Lagrangian.

## The idea

A charge follows the path that makes the **action** $\int L\,dt$ stationary, with

$$L=-mc^2\sqrt{1-\frac{v^2}{c^2}}-q\,\phi+q\,\vec v\cdot\vec A \tag{1}$$

The Euler–Lagrange equations of (1) are the Lorentz force. The momentum conjugate to the position is $\vec P=\gamma m\vec v+q\vec A$, and the Hamiltonian $H=\sqrt{(\vec P-q\vec A)^2c^2+m^2c^4}+q\phi$. The field has the density $\mathcal L=\tfrac{\varepsilon_0}{2}E^2-\tfrac{1}{2\mu_0}B^2-\rho\phi+\vec J\cdot\vec A$, whose equations are the two of Maxwell with sources.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`LagrangianMechanics` has `Lagrangian`, `Action`, `EulerLagrange`, `CanonicalMomentum`, `Hamiltonian` and `FieldDensity`. It adds $mc^2$ to (1) and $-mc^2$ to $H$: constants that change no motion and keep the digits of slow particles.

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

## The action is least on the true path

Units with $q=m=1$, a uniform field $E=1$ along $x$. The true motion is $x=t^2/2$; bend it by $\epsilon\sin\pi t$.

```ndsharp
double Action(double bend) => LagrangianMechanics.Action(1.0, 1.0, t => V(t * t / 2 + bend * Math.Sin(Math.PI * t), 0), (p, t) => -p.X, (p, t) => V(0, 0), 0.0, 1.0);
var bends = Linspace(-0.3, 0.3, 41);
NewFigure(8, 4);
Plot(bends, bends.Select(Action).ToArray(), "#2a78d6", 2);
XLabel("bend of the path"); YLabel("action");
ShowFigure();
Console.WriteLine($"action {Action(0):0.000000}; bent by +0.1 {Action(0.1):0.000000}; by -0.1 {Action(-0.1):0.000000}");
Check(Action(0) < Action(0.01) && Action(0) < Action(-0.01), "stationary on the true motion");
```

![Figure 1](lesson.cs_images/cell-006-1.png)

```text
action 0.333333; bent by +0.1 0.358007; by -0.1 0.358007
```

## Euler and Lagrange in a magnetic field

$B=2$ along $z$, from $\vec A=\tfrac12\vec B\times\vec r$: the true motion is a circle at angular speed 2.

```ndsharp
var field = V(0, 0, 2);
Func<Vector3<double>, double, Vector3<double>> A = (p, t) => Cross(field, p) * 0.5;
var right = LagrangianMechanics.EulerLagrange(1.0, 1.0, t => V(Math.Sin(2 * t), Math.Cos(2 * t)), (p, t) => 0.0, A, 0.3, 1e-4, 1e-4);
var wrong = LagrangianMechanics.EulerLagrange(1.0, 1.0, t => V(Math.Sin(t), Math.Cos(t)), (p, t) => 0.0, A, 0.3, 1e-4, 1e-4);
Console.WriteLine($"left over on the circle at speed 2: {right.Length:0.00000}");
Console.WriteLine($"left over on the circle at speed 1: {wrong.Length:0.00000}");
Check(right.Length < 1e-4 && wrong.Length > 0.5, "Euler-Lagrange");
```

```text
left over on the circle at speed 2: 0.00000
left over on the circle at speed 1: 1.00000
```

## Momentum and energy of a fast electron

```ndsharp
var velocity = V(0.6 * C0, 0.1 * C0);
var a = V(1e-3, 2e-3);
var P = LagrangianMechanics.CanonicalMomentum(Me, -Qe, velocity, a);
double legendre = Dot(P, velocity) - LagrangianMechanics.Lagrangian(Me, -Qe, velocity, 100.0, a);
double H = LagrangianMechanics.Hamiltonian(Me, -Qe, P, 100.0, a);
Console.WriteLine($"P.v - L = {legendre:E6} J");
Console.WriteLine($"H       = {H:E6} J");
Console.WriteLine($"field density of a plane wave: {LagrangianMechanics.FieldDensity(V(0, 300), V(0, 0, 300 / C0), 0.0, V(0, 0), 0.0, V(0, 0)):E1} J/m^3");
Check(Math.Abs(legendre / H - 1) < 1e-9, "Legendre transform");
```

```text
P.v - L = 2.126076E-014 J
H       = 2.126076E-014 J
field density of a plane wave: -1.7E-020 J/m^3
```

### Answer

Yes: the Lagrangian (1). The same form, integrated over space with the field density, gives both the motion of charges and Maxwell's equations.

## Limits

The potentials enter, not the fields: a gauge change adds a total derivative to $L$ and changes nothing. Radiation reaction is not contained in (1).

## Exercises

1. What happens to $\vec P$ under $\vec A\to\vec A+\nabla\chi$?
2. Which quantity is conserved if $\phi$ and $\vec A$ do not depend on $x$?

### Solutions

1. It becomes $\vec P+q\nabla\chi$; $\vec P-q\vec A$ is unchanged.
2. $P_x$.

## Summary

- $L=-mc^2/\gamma-q\phi+q\vec v\cdot\vec A$.
- $\vec P=\gamma m\vec v+q\vec A$.
- The field has a Lagrangian density too.
