# 2.3 Gauss's law for electricity

**Question.** What is the flux of the electric field through a closed surface that surrounds charges?

**You need:** 1.3, 1.4, 2.1. **You get:** Gauss's law, checked on several surfaces.

## The idea

$$\oint_S \vec E\cdot d\vec A = \frac{q_{\text{inside}}}{\varepsilon_0}\qquad\Longleftrightarrow\qquad \nabla\cdot\vec E = \frac{\rho}{\varepsilon_0} \tag{1}$$

Only the charge **inside** counts: not where it is, not the shape of the surface. For one charge at the centre of a sphere it is Coulomb's law: $Kq/r^2 \times 4\pi r^2 = q/\varepsilon_0$. The area grows exactly as fast as the field falls, and that works only because the law is an **inverse square**.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

The left side of (1) is `VectorCalculus.Flux` over a closed surface: `Surfaces.Sphere` or the six faces of `Surfaces.Cube`.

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

A charge off centre, inside one circle and outside another.

```ndsharp
var E = Electrostatics.FieldOf(new PointCharge<double>(1e-9, V(0.3, 0.2)));
NewFigure(7, 6);
Arrows(E, 3, 14);
Circle(1, color: "#eb6834", width: 2);
Circle(0.7, 1.9, -1.4, "#1b9e5a", 2);
Dot2(0.3, 0.2);
Frame(3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The flux through three spheres. $q/\varepsilon_0$ for 1 nC:

```ndsharp
double Out(double x, double radius) => VectorCalculus.Flux(E, Surfaces.Sphere(V(x, 0), radius));
Console.WriteLine($"q / eps0        = {1e-9 / Eps0:0.000} V m");
Console.WriteLine($"radius 1        : {Out(0, 1):0.000}");
Console.WriteLine($"radius 5        : {Out(0, 5):0.000}");
Console.WriteLine($"not containing q: {Math.Abs(Out(3, 1)):0.000}");
```

```text
q / eps0        = 112.941 V m
radius 1        : 112.922
radius 5        : 112.922
not containing q: 0.000
```

## Check

A cube instead of a sphere, face by face.

```ndsharp
double cube = VectorCalculus.Flux(E, Surfaces.Cube(V(0, 0), 1.0));
Console.WriteLine($"cube of side 2  : {cube:0.000}");
Check(Math.Abs(cube - 1e-9 / Eps0) < 0.05, "flux through the cube");
```

```text
cube of side 2  : 112.944
```

### Answer

The flux is the enclosed charge divided by $\varepsilon_0$, for any closed surface. A charge outside contributes nothing: what enters also leaves. The local form says that charge is where field lines are born ($+$) and die ($-$).

## Limits

Gauss's law is always true, but it gives the **field** only when symmetry fixes its direction and makes it constant on the surface (2.4).

## Exercises

1. Flux through a sphere holding $+3$ nC and $-3$ nC?
2. A charge sits at the centre of a cube. Flux through one face?

### Solutions

1. Zero, although the field on the sphere is not zero.
2. $q/6\varepsilon_0$, by symmetry.

## Summary

- $\oint\vec E\cdot d\vec A = q_{\text{inside}}/\varepsilon_0$.
- Locally, $\nabla\cdot\vec E = \rho/\varepsilon_0$.
