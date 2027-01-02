# 5.7 The magnetic dipole

**Question.** What does a small current loop look like from far away?

**You need:** 5.5, 2.6. **You get:** the magnetic moment and the dipole field.

## The idea

There is no magnetic monopole term. The leading one is the **dipole**, with moment $\vec m=\tfrac I2\oint\vec r\times d\vec l$ (current times area):

$$\vec A=\frac{\mu_0}{4\pi}\frac{\vec m\times\vec r}{r^3}, \qquad \vec B=\frac{\mu_0}{4\pi r^3}\,\big(3(\vec m\cdot\hat r)\hat r-\vec m\big) \tag{1}$$

The same shape as the electric dipole field.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.Moment(loop, I)`, `DipoleField(m, p)`, `DipolePotential(m, p)`.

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

A loop of radius 10 cm with 2 A.

```ndsharp
var loop = Loops.About(V(0, 0), 0.1, 2);
var m = Magnetostatics.Moment(loop, 2.0);
Console.WriteLine($"m = ({Math.Abs(m.X):0.0000}, {Math.Abs(m.Y):0.0000}, {m.Z:0.0000}) A m2, I pi R^2 = {2 * Math.PI * 0.01:0.0000}");
```

```text
m = (0.0000, 0.0000, 0.0628) A m2, I pi R^2 = 0.0628
```

## Check

The dipole against Biot–Savart, closer and farther.

```ndsharp
var B = Magnetostatics.BiotSavart(loop, 2.0);
double last = 1;
foreach (var d in new[] { 0.2, 0.5, 2.0 })
{
    var p = V(0.6 * d, 0, 0.8 * d);
    double error = (B(p) - Magnetostatics.DipoleField(m, p)).Length / B(p).Length;
    Console.WriteLine($"r = {d} m: relative difference {error:0.0000}");
    Check(error < last, "better far away");
    last = error;
}
```

```text
r = 0.2 m: relative difference 0.2383
r = 0.5 m: relative difference 0.0357
r = 2 m: relative difference 0.0023
```

### Answer

A dipole: only its moment $IA$ and its direction survive, and the field falls as $1/r^3$. Magnets, loops, the Earth and many particles look like this from afar.

## Limits

Near the loop the approximation fails. Inside a permanent magnet one needs the magnetisation (5.11).

## Exercises

1. The moment of a square loop of side $a$?
2. How does the field on the axis compare with the equator at the same distance?

### Solutions

1. $Ia^2$.
2. Twice as strong.

## Summary

- $m=$ current times area.
- Far field: a dipole, $\propto 1/r^3$.
