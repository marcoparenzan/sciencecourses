# 1.6 Cylindrical and spherical coordinates

**Question.** A wire has a symmetry axis, a point charge a centre. Which coordinates make their fields simple?

**You need:** 1.3, 1.5. **You get:** two coordinate systems and their area and volume elements.

## The idea

**Cylindrical** $(\rho,\varphi,z)$: $x=\rho\cos\varphi$, $y=\rho\sin\varphi$. **Spherical** $(r,\theta,\varphi)$:

$$x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta \tag{1}$$

The small volume is not $dr\,d\theta\,d\varphi$: the sides of the box have lengths $dr$, $r\,d\theta$ and $r\sin\theta\,d\varphi$, so

$$dV = r^2\sin\theta\,dr\,d\theta\,d\varphi \qquad\text{(cylindrical: } \rho\,d\rho\,d\varphi\,dz\text{)} \tag{2}$$

A field with a symmetry has **one** component in the right coordinates: the field of a point charge is along $\hat r$, that of a long wire along $\hat\varphi$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Coordinates.ToSpherical`, `FromSpherical`, `ToCylindrical`, `FromCylindrical` are (1); `Coordinates.SphericalComponents` projects a vector on $\hat r,\hat\theta,\hat\varphi$.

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

One point, the two systems.

```ndsharp
var p = V(1, 2, 2);
var s = Coordinates.ToSpherical(p);
var c = Coordinates.ToCylindrical(p);
Console.WriteLine($"spherical   r = {s.R:0.000}, theta = {s.Theta:0.000}, phi = {s.Phi:0.000}");
Console.WriteLine($"cylindrical rho = {c.Rho:0.000}, phi = {c.Phi:0.000}, z = {c.Z:0.000}");
```

```text
spherical   r = 3.000, theta = 0.841, phi = 1.107
cylindrical rho = 2.236, phi = 1.107, z = 2.000
```

The field of a charge at the origin has only a radial component, whatever the point.

```ndsharp
var E = Electrostatics.FieldOf(new PointCharge<double>(1e-9, V(0, 0)));
var parts = Coordinates.SphericalComponents(E(p), p);
Console.WriteLine($"radial {parts.X:0.000}, theta {Math.Abs(parts.Y):0.000}, phi {Math.Abs(parts.Z):0.000} V/m");
```

```text
radial 0.999, theta 0.000, phi 0.000 V/m
```

## Check

Sum (2) over $r\le 2$: it must give the volume of the ball.

```ndsharp
int n = 200;
double volume = 0, dr = 2.0 / n, dt = Math.PI / n;
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
    {
        double ri = (i + 0.5) * dr, tj = (j + 0.5) * dt;
        volume += ri * ri * Math.Sin(tj) * dr * dt * 2 * Math.PI;
    }
Console.WriteLine($"sum {volume:0.000}, 4 pi R^3 / 3 = {32 * Math.PI / 3:0.000}");
Check(Math.Abs(volume - 32 * Math.PI / 3) < 0.01, "volume of a ball");
```

```text
sum 33.510, 4 pi R^3 / 3 = 33.510
```

### Answer

Spherical coordinates for a centre, cylindrical for an axis. The field then has one component and depends on one variable; the price is the factor $r^2\sin\theta$ or $\rho$ in every integral.

## Limits

The unit vectors $\hat r,\hat\theta,\hat\varphi$ change from point to point, so the divergence and the curl are not the plain derivatives of the components. This course computes them in $x,y,z$.

## Exercises

1. What is the area element on a sphere of radius $R$?
2. At which points is $\varphi$ undefined?

### Solutions

1. $R^2\sin\theta\,d\theta\,d\varphi$.
2. On the $z$ axis.

## Summary

- Choose coordinates that follow the symmetry.
- $dV=r^2\sin\theta\,dr\,d\theta\,d\varphi$, or $\rho\,d\rho\,d\varphi\,dz$.
