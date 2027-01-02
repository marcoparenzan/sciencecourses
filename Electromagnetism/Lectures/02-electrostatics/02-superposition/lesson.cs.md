# 2.2 Superposition and the dipole

**Question.** How is the field of several charges found, and what does a pair $+q$, $-q$ look like from far away?

**You need:** 2.1. **You get:** superposition and the field of a dipole.

## The idea

The fields of several charges **add**:

$$\vec E(\vec r) = \sum_i K q_i\,\frac{\vec r-\vec r_i}{|\vec r-\vec r_i|^3} \tag{1}$$

This is **superposition**, an experimental fact that makes the equations linear. Two charges $\pm q$ at a distance $d$ are a **dipole**, of moment $p = qd$. Far away ($r \gg d$) their fields almost cancel:

$$E_{\text{axis}} \approx \frac{2Kp}{r^3},\qquad E_{\text{side}}\approx\frac{Kp}{r^3} \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.FieldOf(charges...)` is the sum (1) as a field; `Electrostatics.DipoleField` is the ideal dipole.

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

$+1$ nC at $x=-0.5$ m, $-1$ nC at $x=+0.5$ m.

```ndsharp
var E = Electrostatics.FieldOf(new PointCharge<double>(1e-9, V(-0.5, 0)), new PointCharge<double>(-1e-9, V(0.5, 0)));
NewFigure(6, 6);
Arrows(E, 2, 12);
for (int k = 0; k < 12; k++) FieldLine(E, -0.5 + 0.1 * Math.Cos((k + 0.5) * Math.PI / 6), 0.1 * Math.Sin((k + 0.5) * Math.PI / 6), 2);
Dot2(-0.5, 0, "#eb6834"); Dot2(0.5, 0, "#2a78d6");
Frame(2);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The field far away, against the approximations (2). Here $p = 10^{-9}\cdot 1$ C m.

```ndsharp
double moment = 1e-9;
foreach (var r in new[] { 2.0, 10, 50 })
{
    double axis = E(V(r, 0)).Length, side = E(V(0, r)).Length;
    Console.WriteLine($"r = {r,2} m: axis {axis / (2 * K * moment / (r * r * r)):0.0000}, side {side / (K * moment / (r * r * r)):0.0000} of the approximation");
}
```

```text
r =  2 m: axis 1.1378, side 0.9131 of the approximation
r = 10 m: axis 1.0050, side 0.9963 of the approximation
r = 50 m: axis 1.0002, side 0.9999 of the approximation
```

## Check

Ten times further, the dipole field is a thousand times weaker.

```ndsharp
double drop = E(V(20, 0)).Length / E(V(200, 0)).Length;
Console.WriteLine($"ratio {drop:0.0}");
Check(Math.Abs(drop - 1000) < 2, "inverse cube");
```

```text
ratio 1001.2
```

### Answer

Add the fields of the single charges. A dipole seen from far away has a field that falls as $1/r^3$, twice as strong along its axis as to the side. Molecules such as water are dipoles: this is why neutral matter still interacts electrically.

## Limits

(2) is an approximation: at $r=2d$ it is off by more than ten per cent on the axis. Near the charges only the sum (1) is right.

## Exercises

1. Field at the midpoint of two equal charges $+q$?
2. In which direction does the dipole field point on the side axis?

### Solutions

1. Zero: the two fields cancel.
2. Opposite to the dipole moment (which points from $-q$ to $+q$).

## Summary

- Fields add.
- A dipole has $p=qd$ and a far field in $1/r^3$.
