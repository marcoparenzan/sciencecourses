# 5.9 Magnetic multipoles at every order

**Question.** A pair of opposed coils has no magnetic dipole moment. What field does it make far away?

**You need:** 5.8, 3.5. **You get:** the magnetic moments $M_{lm}$ of any loop.

## The idea

Outside the sphere that holds the wire there is no current, so $\vec H=-\nabla\phi_m$ and $\phi_m$ obeys Laplace's equation:

$$\phi_m=\sum_{l\ge1,m}\frac{M_{lm}}{2l+1}\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}, \qquad M_{lm}=\frac{I}{l+1}\oint(\vec r\times d\vec l\,)\cdot\nabla\big(r^lY^*_{lm}\big) \tag{1}$$

There is no $l=0$ term: no magnetic charge. The term $l=1$ is the dipole $\vec m$; opposed coils start at $l=2$, and their field falls as $1/r^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMultipoles.Moment(wire, I, l, m)` is $M_{lm}$, `Potential(wire, I, order)` the series for $\phi_m$ and `Field(wire, I, order)` the one for $\vec B=\mu_0\vec H$.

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

Two coils of 20 cm, 20 cm apart, with 1 A in opposite senses.

```ndsharp
var upper = Curves.Circle(V(0, 0, 0.1), 0.2);
var lower = Curves.Circle(V(0, 0, -0.1), 0.2);
foreach (var l in new[] { 1, 2, 4 })
{
    double sum = MagneticMultipoles.Moment(upper, 1.0, l, 0).Re + MagneticMultipoles.Moment(lower, -1.0, l, 0).Re;
    Console.WriteLine($"M_{l}0 = {(Math.Abs(sum) < 1e-9 ? 0 : sum):0.000000} A m^{l}");
}
var point = V(0.5, 0.3, 1.5);
var exact = Magnetostatics.BiotSavart(upper, 1.0, 400)(point) + Magnetostatics.BiotSavart(lower, -1.0, 400)(point);
var series = MagneticMultipoles.Field(upper, 1.0, 6)(point) + MagneticMultipoles.Field(lower, -1.0, 6)(point);
Console.WriteLine($"Biot-Savart B = ({exact.X:E3}, {exact.Y:E3}, {exact.Z:E3}) T");
Console.WriteLine($"up to l = 6 B = ({series.X:E3}, {series.Y:E3}, {series.Z:E3}) T");
Check((exact - series).Length < 1e-3 * exact.Length, "the series is the field");
```

```text
M_10 = 0.000000 A m^1
M_20 = 0.031706 A m^2
M_40 = -0.001702 A m^4
Biot-Savart B = (1.136E-009, 6.817E-010, 1.396E-009) T
up to l = 6 B = (1.136E-009, 6.817E-010, 1.396E-009) T
```

## The picture

The field on the axis: one coil, and the opposed pair.

```ndsharp
var z = Linspace(0.5, 3, 60);
var one = Magnetostatics.BiotSavart(upper, 1.0);
var back = Magnetostatics.BiotSavart(lower, -1.0);
NewFigure(8, 4);
Plot(z.Select(Math.Log10).ToArray(), z.Select(s => Math.Log10(Math.Abs(one(V(0, 0, s)).Z))).ToArray(), "#2a78d6", 2, label: "one coil (dipole)");
Plot(z.Select(Math.Log10).ToArray(), z.Select(s => Math.Log10(Math.Abs(one(V(0, 0, s)).Z + back(V(0, 0, s)).Z))).ToArray(), "#eb6834", 2, label: "opposed pair (quadrupole)");
XLabel("log10 of z (m)"); YLabel("log10 of |B_z| (T)"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-008-1.png)

### Answer

A quadrupole field: $M_{10}$ cancels, $M_{20}$ does not, and $B$ falls as $1/r^4$ instead of $1/r^3$. It is how stray fields are kept small.

## Limits

The series holds outside the smallest sphere that contains the wire. Currents spread in a volume have the same moments with $\vec J\,dV$ in place of $I\,d\vec l$.

## Exercises

1. Why is there no $l=0$ term?
2. The two coils carry current in the same sense: which is the first moment?

### Solutions

1. $\nabla\cdot\vec B=0$: there are no magnetic charges.
2. The dipole, $l=1$, twice that of one coil.

## Summary

- Outside the sources $\vec H=-\nabla\phi_m$, expanded in spherical harmonics.
- The first moment that survives sets how fast the field falls.
