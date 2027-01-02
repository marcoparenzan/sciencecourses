# 5.2 Gauss's law for magnetism

**Question.** What is the flux of $\vec B$ through a closed surface?

**You need:** 2.3, 5.1. **You get:** the absence of magnetic charges, checked.

## The idea

$$\oint_S\vec B\cdot d\vec A = 0\qquad\Longleftrightarrow\qquad\nabla\cdot\vec B = 0 \tag{1}$$

for **every** closed surface. There is no magnetic charge: field lines of $\vec B$ do not start or end. Cutting a magnet gives two magnets, never a lonely north pole.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Flux` of a `Magnetostatics.BiotSavart` field over closed and open surfaces; `VectorCalculus.Divergence` for the local form.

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

Side by side: the field of a charge, that leaves the circle, and of a current loop, that goes through it and back.

```ndsharp
var E = Electrostatics.FieldOf(new PointCharge<double>(1e-9, V(0, 0)));
var B = Magnetostatics.BiotSavart(Loops.About(V(0, 0), 0.5, 0), 1.0);
NewFigure(10, 5);
Subplot(1, 2, 1); Arrows(E, 2, 12); Circle(1.2, color: "#eb6834", width: 2); Dot2(0, 0); Frame(2); Title("E of a charge");
Subplot(1, 2, 2); Arrows(B, 2, 12); Circle(1.2, color: "#eb6834", width: 2); Dot2(0, 0.5); Dot2(0, -0.5); Frame(2); Title("B of a loop");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Through a sphere of radius 1.2 m, and through an **open** disc across the loop.

```ndsharp
var ball = Surfaces.Sphere(V(0, 0), 1.2);
var disc = Surfaces.DiscAbout(V(0, 0), 0.3, 0);
Console.WriteLine($"E through the sphere: {VectorCalculus.Flux(E, ball):0.000} V m");
Console.WriteLine($"B through the sphere: {Math.Abs(VectorCalculus.Flux(B, ball)) * 1e9:0.000} nWb");
Console.WriteLine($"B through the disc  : {VectorCalculus.Flux(B, disc, 60) * 1e9:0.000} nWb");
```

```text
E through the sphere: 112.922 V m
B through the sphere: 0.000 nWb
B through the disc  : 417.794 nWb
```

## Check

The divergence is zero at every point away from the wire.

```ndsharp
foreach (var p in new[] { V(0, 0), V(0.4, 0.2, 0.1), V(1.5, -1, 0.5) })
    Check(Math.Abs(VectorCalculus.Divergence(B, p)) < 1e-6, "div B = 0");
Console.WriteLine("div B = 0 at three points");
```

```text
div B = 0 at three points
```

### Answer

Zero, always. Every line of $\vec B$ that leaves a volume also enters it. An open surface can have a flux (that is what Faraday's law uses), a closed one cannot.

## Limits

No magnetic monopole has been observed. If one were, (1) would get a source term like (1) of 2.3.

## Exercises

1. The flux of $\vec B$ through one end of a closed cylinder is $\Phi$. What leaves through the rest?
2. Can $\vec B = (x, 0, 0)$ be a magnetic field?

### Solutions

1. $-\Phi$.
2. No: its divergence is 1.

## Summary

- $\nabla\cdot\vec B=0$: no magnetic charges.
- All closed surfaces have zero magnetic flux.
