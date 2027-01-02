# 3.5 Spherical harmonics: no symmetry asked

**Question.** Charges scattered at random have no axis. How is their potential expanded then?

**You need:** 3.4, 2.6. **You get:** the functions $Y_{lm}$ and the multipole moments $q_{lm}$.

## The idea

Without axial symmetry the angles $\theta$ and $\phi$ separate together into the **spherical harmonics**

$$Y_{lm}(\theta,\phi)=\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)\,e^{im\phi}, \qquad \oint Y_{lm}Y^*_{l'm'}\,d\Omega=\delta_{ll'}\delta_{mm'} \tag{1}$$

Outside all the charges

$$V=\frac{1}{\varepsilon_0}\sum_{l,m}\frac{q_{lm}}{2l+1}\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}, \qquad q_{lm}=\sum_i q_i\,r_i^l\,Y^*_{lm}(\theta_i,\phi_i) \tag{2}$$

Inside a sphere held at any $V(\theta,\phi)$ the same functions are used with $(r/R)^l$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Harmonics.Y(l, m, θ, φ)` returns (real, imaginary); `Moment(charges, l, m)` is $q_{lm}$, `Potential(charges, p, order)` is (2), and `InsideSphere(surface, R, r, θ, φ, order)` solves the interior problem.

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

Three charges with no symmetry, and a far point.

```ndsharp
PointCharge<double>[] charges = [new(1e-9, V(0.1, 0.2, -0.1)), new(-2e-9, V(-0.15, 0, 0.1)), new(1.5e-9, V(0, -0.2, 0.05))];
var point = V(0.9, -0.6, 0.7);
double exact = Electrostatics.Potential(charges, point);
var orders = Enumerable.Range(0, 9).ToArray();
var error = orders.Select(L => Math.Abs(Harmonics.Potential(charges, point, L) - exact)).ToArray();
foreach (var L in new[] { 0, 1, 2, 4, 8 })
    Console.WriteLine($"up to l = {L}: V = {Harmonics.Potential(charges, point, L):0.000000} V   (exact {exact:0.000000} V)");
Check(error[8] < 1e-4 * Math.Abs(exact), "the series converges");
```

```text
up to l = 0: V = 3.487847 V   (exact 4.595759 V)
up to l = 1: V = 4.590931 V   (exact 4.595759 V)
up to l = 2: V = 4.610217 V   (exact 4.595759 V)
up to l = 4: V = 4.596116 V   (exact 4.595759 V)
up to l = 8: V = 4.595759 V   (exact 4.595759 V)
```

## The picture

On the whole each order divides the error by about the ratio of the distance to the size of the charges; a single order can do better or worse, as $l=1$ does here.

```ndsharp
NewFigure(8, 4);
Plot(orders.Select(L => (double)L).ToArray(), error.Select(e => Math.Log10(e)).ToArray(), "#2a78d6", 2);
XLabel("highest l"); YLabel("log10 of the error (V)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-008-1.png)

## A sphere with no axis

The surface of a sphere of radius 2 is held at $V=xy+z$, a harmonic function: inside, the potential is $xy+z$ itself.

```ndsharp
Func<double, double, double> surface = (theta, phi) => { var s = Coordinates.FromSpherical(2.0, theta, phi); return s.X * s.Y + s.Z; };
var inside = Coordinates.FromSpherical(1.1, 0.8, 2.3);
double series = Harmonics.InsideSphere(surface, 2.0, 1.1, 0.8, 2.3, 3, 40);
Console.WriteLine($"series {series:0.0000} V, x y + z = {inside.X * inside.Y + inside.Z:0.0000} V");
Check(Math.Abs(series - (inside.X * inside.Y + inside.Z)) < 5e-3, "inside the sphere");
```

```text
series 0.4575 V, x y + z = 0.4570 V
```

### Answer

With $Y_{lm}$: one number $q_{lm}$ for every pair, $2l+1$ of them at order $l$ (1 charge, 3 dipole components, 5 quadrupole ones).

## Limits

Equation (2) holds outside the smallest sphere that contains the charges. The moments above the first that does not vanish depend on the origin.

## Exercises

1. How many independent moments has order $l=3$?
2. Which $q_{1m}$ vanish for a dipole along $z$?

### Solutions

1. $2l+1=7$.
2. $q_{1,\pm1}$; only $q_{10}$ is left.

## Summary

- $Y_{lm}$ are the angular parts of the solutions of Laplace's equation.
- $q_{lm}$ measure the charges; $1/r^{l+1}$ orders them.
