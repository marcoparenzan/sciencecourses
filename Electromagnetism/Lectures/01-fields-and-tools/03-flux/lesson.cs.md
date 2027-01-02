# 1.3 Through a surface: flux

**Question.** Gauss's laws speak of the flux through a closed surface. How is a flux computed?

**You need:** 1.1. **You get:** the flux through flat and curved surfaces.

## The idea

Flux counts how much of a field crosses a surface. Cut the surface into small pieces of area $dA$ with normal $\hat n$, take the part of the field **along the normal**, and add:

$$\Phi = \int_S \vec F\cdot d\vec A = \int_S \vec F\cdot\hat n\,dA \tag{1}$$

If $\vec F$ is the velocity of water, $\Phi$ is litres per second. A uniform field through a flat surface of area $A$ tilted by $\theta$ gives $\Phi = F A\cos\theta$. For a closed surface the normal points **out**.

With a surface $\vec s(u,v)$, the piece of area with its normal is $d\vec A = \partial_u\vec s \times \partial_v \vec s \; du\,dv$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Flux(field, surface)` is sum (1). `Surfaces` has spheres, discs, patches and cubes, all with the normal of $\partial_u\vec s\times\partial_v\vec s$.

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

The flux of a uniform field through a tilted square: only the shadow of the square across the field counts.

```ndsharp
NewFigure(6, 5);
for (int k = -3; k <= 3; k++) Arrow(3.2, 0, "#8c8c8c", -1.6, 0.4 * k, width: 1);
double tilt = Math.PI / 3;
Plot([-Math.Sin(tilt), Math.Sin(tilt)], [-Math.Cos(tilt), Math.Cos(tilt)], "#2a78d6", 3, label: "surface");
Arrow(0.9 * Math.Cos(tilt), -0.9 * Math.Sin(tilt), "#eb6834", label: "normal");
Frame(1.8);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A field of strength 1 along $x$, a unit square tilted by several angles.

```ndsharp
var Uniform = Fields.Uniform(V(1, 0));
foreach (var degrees in new[] { 0, 30, 60, 90 })
{
    double a = degrees * Math.PI / 180;
    var square = Surfaces.Patch(V(0, 0), V(-Math.Sin(a), Math.Cos(a)), V(0, 0, 1));
    double phi = VectorCalculus.Flux(Uniform, square);
    Console.WriteLine($"angle {degrees,2}: flux {(Math.Abs(phi) < 1e-9 ? 0 : phi):0.000}, cosine {(Math.Abs(Math.Cos(a)) < 1e-9 ? 0 : Math.Cos(a)):0.000}");
}
```

```text
angle  0: flux 1.000, cosine 1.000
angle 30: flux 0.866, cosine 0.866
angle 60: flux 0.500, cosine 0.500
angle 90: flux 0.000, cosine 0.000
```

## Check

Through a **closed** sphere: the field $(x,y,z)$ is normal to it everywhere, so the flux is $r \cdot 4\pi r^2$. A uniform field enters on one side and leaves on the other.

```ndsharp
var Radial = Fields.Linear(V(1, 0, 0), V(0, 1, 0), V(0, 0, 1));
double r = 1.5;
var ball = Surfaces.Sphere(V(0, 0), r);
double radial = VectorCalculus.Flux(Radial, ball), through = VectorCalculus.Flux(Uniform, ball);
Console.WriteLine($"radial field {radial:0.00}, expected {4 * Math.PI * r * r * r:0.00}");
Console.WriteLine($"uniform field {Math.Abs(through):0.000}");
Check(Math.Abs(radial - 4 * Math.PI * r * r * r) < 0.01 && Math.Abs(through) < 1e-6, "flux through a sphere");
```

```text
radial field 42.40, expected 42.41
uniform field 0.000
```

### Answer

Flux is the sum of the normal component times area. Tilting the surface scales it by the cosine of the angle; through a closed surface, what enters counts negative and what leaves positive. A uniform field gives zero through any closed surface.

## Limits

An open surface has two sides, and the sign depends on which normal is chosen. Surfaces with corners are computed face by face.

## Exercises

1. Flux of the uniform field through a unit square parallel to it?
2. What is the flux of $(x,y,z)$ through a sphere of radius 2?

### Solutions

1. Zero.
2. $4\pi\cdot 2^3 = 32\pi$.

## Summary

- Flux adds the normal component over a surface.
- Closed surfaces use the outward normal.
- Net flux through a closed surface is what is produced inside (1.4).
