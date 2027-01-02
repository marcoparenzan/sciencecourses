# 1.4 Divergence: what is born at a point

**Question.** The flux out of a closed surface is a fact about the whole surface. Is there a local version?

**You need:** 1.3. **You get:** the divergence and the divergence theorem.

## The idea

Take a very small volume round a point. The flux out of it, **per unit volume**, is the **divergence**:

$$\nabla\cdot\vec F = \lim_{V\to 0}\frac{1}{V}\oint_{\partial V}\vec F\cdot d\vec A = \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z} \tag{1}$$

Positive: a source. Negative: a sink. Zero: what enters leaves.

Adding small volumes, the inner faces cancel in pairs and only the outer surface remains. This is the **divergence theorem**:

$$\oint_{\partial V}\vec F\cdot d\vec A = \int_V \nabla\cdot\vec F\,dV \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Divergence(field, point)` uses (1) with central differences; `VectorCalculus.Flux` over `Surfaces.Cube` and `VectorCalculus.VolumeIntegral` are the two sides of (2).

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

The field $\vec F = (x^2, 0, 0)$ grows with $x$: more leaves a small box than enters it.

```ndsharp
var F = Fields.Square<double>();
var x = Linspace(0, 2, 101);
NewFigure(7, 4);
Plot(x, x.Select(v => F(V(v, 0)).X).ToArray(), "#2a78d6", 2, label: "F_x = x^2");
Plot(x, x.Select(v => VectorCalculus.Divergence(F, V(v, 0))).ToArray(), "#eb6834", 2, label: "divergence = 2x");
XLabel("x"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Flux out of a small sphere round $(1,0,0)$, divided by its volume, as the sphere shrinks.

```ndsharp
foreach (var radius in new[] { 0.5, 0.1, 0.01 })
{
    double volume = 4 * Math.PI * radius * radius * radius / 3;
    Console.WriteLine($"radius {radius,4}: flux / volume = {VectorCalculus.Flux(F, Surfaces.Sphere(V(1, 0), radius)) / volume:0.000}");
}
Console.WriteLine($"derivative at the point: {VectorCalculus.Divergence(F, V(1, 0)):0.000}");
```

```text
radius  0.5: flux / volume = 2.000
radius  0.1: flux / volume = 2.000
radius 0.01: flux / volume = 2.000
derivative at the point: 2.000
```

## Check

The theorem on the cube $[0,1]^3$ for $\vec F=(x^2,0,0)$: only the faces $x=0$ and $x=1$ count, and $\int 2x\,dV = 1$.

```ndsharp
double surface = VectorCalculus.Flux(F, Surfaces.Cube(V(0.5, 0.5, 0.5), 0.5));
double inside = VectorCalculus.VolumeIntegral(p => VectorCalculus.Divergence(F, p), V(0, 0, 0), V(1, 1, 1), 20);
Console.WriteLine($"flux {surface:0.000}, volume integral {inside:0.000}");
Check(Math.Abs(surface - inside) < 1e-6, "divergence theorem");
```

```text
flux 1.000, volume integral 1.000
```

### Answer

The local version of the flux is the divergence: flux per unit volume, computed with three derivatives. The divergence theorem turns every law about a closed surface into a law at each point, and back.

## Limits

The limit needs a field with derivatives. At a point charge the field is not defined: the divergence is zero around it, and all the flux comes from the point itself (2.3).

## Exercises

1. Divergence of $(x,y,z)$?
2. Divergence of $(-y,x,0)$?

### Solutions

1. 3.
2. 0: it only goes round.

## Summary

- $\nabla\cdot\vec F$ is the flux out per unit volume.
- Divergence theorem: surface flux equals the sum of the divergence inside.
