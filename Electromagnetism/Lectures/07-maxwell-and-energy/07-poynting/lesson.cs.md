# 7.7 Poynting's theorem: where energy flows

**Question.** A resistor heats up. By which road does the energy arrive?

**You need:** 1.3, 4.4, 7.6. **You get:** the Poynting vector and the energy balance.

## The idea

From Maxwell's equations follows a conservation law for energy:

$$\frac{d}{dt}\int_V u\,dV + \oint_{\partial V}\vec S\cdot d\vec A = -\int_V\vec J\cdot\vec E\,dV,\qquad\vec S=\frac{\vec E\times\vec B}{\mu_0} \tag{1}$$

$\vec S$, the **Poynting vector**, is the power crossing a unit area. $\vec J\cdot\vec E$ is the power the fields give to the charges.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.Poynting(E, B)` is $\vec S$; its flux through `Surfaces.CylinderSide` is the power crossing the surface of the wire.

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

## The picture

A resistive wire of radius 1 mm, seen end on. $E$ runs along the wire, towards you; $B$ circles it. $\vec S$ points **inwards**.

```ndsharp
double a = 1e-3, length = 1, current = 2, volts = 3;
Vector3<double> B(Vector3<double> p)
{
    double r2 = p.X * p.X + p.Y * p.Y;
    var outside = Magnetostatics.WireField(current, p);
    return r2 >= a * a ? outside : outside * (r2 / (a * a));
}
Vector3<double> S(Vector3<double> p) => FieldEnergy.Poynting(V(0, 0, volts / length), B(p));
NewFigure(6, 6);
Arrows(p => S(0.001 * p), 3, 12, "#eb6834");
Circle(1, color: "#2a78d6", width: 2);
Frame(3);
XLabel("mm");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The flux of $\vec S$ through the side of the wire, outward positive.

```ndsharp
double through = VectorCalculus.Flux(S, Surfaces.CylinderSide(a, length), 200);
Console.WriteLine($"power through the surface {through:0.00} W, V I = {volts * current:0.00} W");
```

```text
power through the surface -6.00 W, V I = 6.00 W
```

## Check

Steady state, so the stored energy is constant and (1) says: inflow equals the Joule heat $\int\vec J\cdot\vec E\,dV$.

```ndsharp
double joule = current / (Math.PI * a * a) * (volts / length) * Math.PI * a * a * length;
Console.WriteLine($"Joule heat {joule:0.00} W");
Check(Math.Abs(-through - joule) < 0.01, "Poynting");
```

```text
Joule heat 6.00 W
```

### Answer

It enters **from the side**, through the space around the wire: the flux of $\vec E\times\vec B/\mu_0$ into the surface is exactly $VI$. The source fills the space with fields, the wires guide them, and the energy flows where both fields are.

## Limits

Only the flux through a closed surface has an undisputed meaning; $\vec S$ at a point is the usual, not the only possible, choice.

## Exercises

1. Where does the energy flow in a coaxial cable?
2. $\vec S$ for $E$ and $B$ parallel?

### Solutions

1. In the insulator between the conductors, along the cable.
2. Zero.

## Summary

- $\vec S=\vec E\times\vec B/\mu_0$ is the power per unit area.
- Circuit power $VI$ travels in the fields.
