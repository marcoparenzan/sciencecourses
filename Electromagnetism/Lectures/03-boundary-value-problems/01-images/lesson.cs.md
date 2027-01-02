# 3.1 The method of images

**Question.** A charge near a metal plate draws charge to the surface. How can the field be found without knowing where that charge goes?

**You need:** 2.8. **You get:** images for a plane and a sphere, and why they are right.

## The idea

In the region outside the conductor the potential must satisfy Laplace's equation, have the given charge, and be zero on the conductor. **Uniqueness**: only one function does all three. So any trick that meets the conditions is the answer.

For a grounded plane, put a charge $-q$ in the mirror point. For a grounded sphere of radius $a$ and a charge at distance $d$, put

$$q' = -q\,\frac{a}{d}\quad\text{at distance}\quad \frac{a^2}{d} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.PlaneImage` and `SphereImage` return the image charge; `Electrostatics` sums the two.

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

```ndsharp
var real = new PointCharge<double>(1e-9, V(0, 1));
var image = BoundaryValues.PlaneImage(real);
var E = Electrostatics.FieldOf(real, image);
NewFigure(7, 7);
for (int k = 0; k < 16; k++) FieldLine(E, 0.1 * Math.Cos((k + 0.5) * Math.PI / 8), 1 + 0.1 * Math.Sin((k + 0.5) * Math.PI / 8), 3);
Plot([-3, 3], [0, 0], "#eb6834", 3);
Dot2(0, 1);
XLim(-3, 3); YLim(0, 3); AxisEqual();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## The induced charge

On the plane $\sigma=\varepsilon_0E_y$. Its total must be $-q$, and the charge is pulled with the force of the image.

```ndsharp
double total = 0, h = 0.002;
for (double rho = h / 2; rho < 200; rho += h)
    total += Eps0 * E(V(rho, 0)).Y * 2 * Math.PI * rho * h;
var force = Electrostatics.Force(real, image);
Console.WriteLine($"induced charge within 200 m {total * 1e9:0.000} nC");
Console.WriteLine($"force on the charge {force.Y * 1e9:0.000} nN (towards the plate)");
Check(Math.Abs(total / 1e-9 + 1) < 0.01, "total induced charge");
```

```text
induced charge within 200 m -0.995 nC
force on the charge -2.247 nN (towards the plate)
```

## The sphere

With (1) the potential is zero on the whole sphere.

```ndsharp
var outside = new PointCharge<double>(1e-9, V(2, 0));
var inner = BoundaryValues.SphereImage(outside, 1.0);
Console.WriteLine($"image {inner.Q * 1e9} nC at x = {inner.At.X}");
foreach (var angle in new[] { 0.0, 1, 2, 3 })
{
    double v = Electrostatics.Potential<double>([outside, inner], V(Math.Cos(angle), Math.Sin(angle)));
    Check(Math.Abs(v) < 1e-9, "zero on the sphere");
}
Console.WriteLine("V = 0 at four points of the sphere");
```

```text
image -0.5 nC at x = 0.5
V = 0 at four points of the sphere
```

### Answer

Replace the conductor by fictitious charges placed where the field is not wanted, so that the surface stays at zero potential. Uniqueness guarantees that the field outside is the true one.

## Limits

Images exist only for simple shapes. Below the plane the computed field is meaningless: there the true field is zero.

## Exercises

1. A charge between two perpendicular grounded planes: how many images?
2. What does $q'$ become when $d$ is just above $a$?

### Solutions

1. Three.
2. About $-q$, just below the surface: the sphere looks like a plane.

## Summary

- Uniqueness: a potential with the right sources and boundary values is the solution.
- Plane: mirror charge. Sphere: $-qa/d$ at $a^2/d$.
