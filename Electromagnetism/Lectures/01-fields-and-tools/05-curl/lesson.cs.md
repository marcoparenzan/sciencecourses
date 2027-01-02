# 1.5 Curl: how much a field turns

**Question.** The circulation is a fact about a whole loop. Is there a local version?

**You need:** 1.2, 1.4. **You get:** the curl and Stokes' theorem.

## The idea

Take a very small loop of area $A$ with normal $\hat n$. The circulation **per unit area** is the component of the **curl** along $\hat n$:

$$(\nabla\times\vec F)\cdot\hat n = \lim_{A\to 0}\frac1A\oint_{\partial A}\vec F\cdot d\vec l \tag{1}$$

$$\nabla\times\vec F = \Big(\partial_yF_z-\partial_zF_y,\;\partial_zF_x-\partial_xF_z,\;\partial_xF_y-\partial_yF_x\Big) \tag{2}$$

Adding small loops, the inner sides cancel and only the rim remains: **Stokes' theorem**

$$\oint_{\partial S}\vec F\cdot d\vec l = \int_S(\nabla\times\vec F)\cdot d\vec A \tag{3}$$

The direction of the rim and the normal follow the right hand rule.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Curl(field, point)` is (2); `Surfaces.Dome` with `Curves.Circle` are the two sides of Stokes\' theorem (3).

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

A shear flow, $\vec F = (y, 0)$: nothing goes visibly round, yet a small paddle wheel would turn.

```ndsharp
var Shear = Fields.Linear(V(0, 1), V(0, 0), V(0, 0));
NewFigure(6, 6);
for (int k = -5; k <= 5; k++) if (k != 0) Arrow(0.5 * 0.3 * k, 0, "#8c8c8c", -0.5, 0.3 * k, width: 1.5);
Circle(0.4, color: "#eb6834", width: 2);
Frame(1.8);
Title("shear (y, 0) and a loop");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Circulation over area for shrinking loops, then the derivative formula.

```ndsharp
foreach (var radius in new[] { 0.5, 0.1, 0.01 })
    Console.WriteLine($"radius {radius,4}: circulation / area = {VectorCalculus.LineIntegral(Shear, Curves.Circle(V(0.3, 0.2), radius)) / (Math.PI * radius * radius):0.000}");
var c = VectorCalculus.Curl(Shear, V(0.3, 0.2));
Console.WriteLine($"z component of the curl: {c.Z:0.000}");
```

```text
radius  0.5: circulation / area = -1.000
radius  0.1: circulation / area = -1.000
radius 0.01: circulation / area = -1.000
z component of the curl: -1.000
```

## Check

Stokes on a **curved** surface: the upper half sphere has the unit circle as its rim. The field is $(-y, x, z)$.

```ndsharp
var G = Fields.Linear(V(0, -1, 0), V(1, 0, 0), V(0, 0, 1));
double rim = VectorCalculus.LineIntegral(G, Curves.Circle(V(0, 0), 1.0));
double dome = VectorCalculus.Flux(Fields.CurlOf(G), Surfaces.Dome(V(0, 0), 1.0), 60);
Console.WriteLine($"round the rim {rim:0.000}, through the dome {dome:0.000}");
Check(Math.Abs(rim - dome) < 0.01, "Stokes");
```

```text
round the rim 6.283, through the dome 6.281
```

### Answer

The local version of the circulation is the curl: circulation per unit area, a vector along the axis of rotation. The shear has curl $-1$: a field can turn locally without any closed line. Stokes' theorem lets the same law be written on a loop or at a point, and it does not matter which surface spans the loop.

## Limits

Curl and divergence need derivatives, which magnify noise in measured data. The integral forms are steadier.

## Exercises

1. Curl of $(x,y,z)$?
2. Why is $\nabla\cdot(\nabla\times\vec F)=0$?

### Solutions

1. Zero.
2. By (3), the flux of a curl through a closed surface is the circulation round an empty rim.

## Summary

- $\nabla\times\vec F$ is the circulation per unit area.
- Stokes: circulation round the rim equals the flux of the curl.
