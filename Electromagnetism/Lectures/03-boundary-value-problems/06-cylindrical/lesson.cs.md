# 3.6 Separation in polar coordinates: the cylinder

**Question.** A long metal rod is put across a uniform field. How does the field bend?

**You need:** 3.4. **You get:** the potential round a cylinder.

## The idea

In polar coordinates the separated solutions of Laplace's equation are $\ln\rho$ and $\rho^{\pm m}\cos m\varphi$. Far away the potential must be $-E_0\rho\cos\varphi$; on the rod it must be constant. Only $m=1$ is needed:

$$V=-E_0\left(\rho-\frac{a^2}{\rho}\right)\cos\varphi \tag{1}$$

At the top of the rod the field is $2E_0$, less than the $3E_0$ of a sphere.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.CylinderInField(E0, a, ρ, φ)` is (1); `Coordinates.ToCylindrical` turns a point into $(\rho,\varphi)$.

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

Equipotentials around a rod of radius 1.

```ndsharp
var grid = Linspace(-3, 3, 121);
var z = grid.Select(y => grid.Select(x =>
{
    var c = Coordinates.ToCylindrical(V(x, y));
    return c.Rho < 1 ? 0 : BoundaryValues.CylinderInField(1.0, 1.0, c.Rho, c.Phi);
}).ToArray()).ToArray();
NewFigure(7, 7);
Contour(grid, grid, z, [-2.5, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5], "#2a78d6");
Circle(1, color: "#eb6834", width: 3);
Frame(3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

The field at the surface, and the radial derivative.

```ndsharp
double h = 1e-7;
double Er(double phi) => -(BoundaryValues.CylinderInField(1.0, 1.0, 1 + h, phi) - BoundaryValues.CylinderInField(1.0, 1.0, 1, phi)) / h;
Console.WriteLine($"E / E0 at phi = 0: {Er(0):0.000}, at phi = 90 degrees: {Math.Abs(Er(Math.PI / 2)):0.000}");
Check(Math.Abs(Er(0) - 2) < 1e-4, "twice the field");
```

```text
E / E0 at phi = 0: 2.000, at phi = 90 degrees: 0.000
```

### Answer

The rod carries an induced dipole per unit length; the field doubles on the sides facing the field and vanishes on the other two.

## Limits

An infinitely long rod: near the ends of a real one the field is stronger. Thin points concentrate it far more than a smooth cylinder.

## Exercises

1. Why is there no $\ln\rho$ term?
2. What is $\sigma$ on the surface?

### Solutions

1. The rod has no net charge.
2. $2\varepsilon_0E_0\cos\varphi$.

## Summary

- Polar separation: $\rho^{\pm m}\cos m\varphi$.
- A metal rod doubles a transverse field at its sides.
