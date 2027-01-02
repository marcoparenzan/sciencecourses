# 5.8 The magnetic scalar potential and shielding

**Question.** Electrostatics has a potential. Can magnetism borrow it, and how does a metal box keep a field out?

**You need:** 5.7, 5.5. **You get:** $\vec H=-\nabla\phi_m$ where no current flows, and the shielding factor of a shell.

## The idea

Where $\vec J=0$, $\nabla\times\vec H=0$, so $\vec H=-\nabla\phi_m$. A loop of current has

$$\phi_m=\frac{I\,\Omega}{4\pi} \tag{1}$$

with $\Omega$ the solid angle under which a surface bounded by the loop is seen. The price of a single value is a jump of $I$ across that surface. In linear matter $\phi_m$ obeys Laplace's equation, so a shell of permeability $\mu_r$ and radii $a<b$ in a uniform field is solved like a dielectric one:

$$\frac{B_{inside}}{B_0}=\frac{9\mu_r}{(2\mu_r+1)(\mu_r+2)-2(a/b)^3(\mu_r-1)^2} \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticScalar.LoopPotential(surface, I, p)` is (1), `DipolePotential` and `MagnetisedSphere` the other sources, `Shielding(a, b, μr)` is (2).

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

## The field from the potential

A loop of radius 1 m with 3 A: $-\nabla\phi_m$ against Biot and Savart.

```ndsharp
var disc = Surfaces.Disc(V(0, 0), 1.0);
var at = V(0.3, 0.2, 0.9);
var fromPotential = -VectorCalculus.Gradient<double>(p => MagneticScalar.LoopPotential(disc, 3.0, p), at, 1e-4);
var fromWire = Magnetostatics.BiotSavart(Curves.Circle(V(0, 0), 1.0), 3.0, 400)(at) / Mu0;
Console.WriteLine($"-grad phi   H = ({fromPotential.X:0.0000}, {fromPotential.Y:0.0000}, {fromPotential.Z:0.0000}) A/m");
Console.WriteLine($"Biot-Savart H = ({fromWire.X:0.0000}, {fromWire.Y:0.0000}, {fromWire.Z:0.0000}) A/m");
Check((fromPotential - fromWire).Length < 2e-3 * fromWire.Length, "same field");
```

```text
-grad phi   H = (0.1363, 0.0909, 0.5727) A/m
Biot-Savart H = (0.1363, 0.0909, 0.5727) A/m
```

## The picture

How much of the outside field gets into a shell, against its permeability. The radii are examples.

```ndsharp
var decades = Linspace(0, 5, 200);
NewFigure(8, 4);
foreach (var (ratio, color) in new[] { (0.99, "#2a78d6"), (0.9, "#eb6834"), (0.5, "#1b9e5a") })
    Plot(decades, decades.Select(d => Math.Log10(MagneticScalar.Shielding(ratio, 1.0, Math.Pow(10, d)))).ToArray(), color, 2, label: $"a/b = {ratio}");
XLabel("log10 of the relative permeability"); YLabel("log10 of B inside / B outside"); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-008-1.png)

## Compute

A 2 mm wall on a shell of 20 cm outer radius, with $\mu_r=20000$, in the field of the Earth.

```ndsharp
double factor = MagneticScalar.Shielding(0.198, 0.2, 20000);
Console.WriteLine($"inside {factor * 50e-6 * 1e9:0.0} nT of 50 uT: reduced {1 / factor:0} times");
Console.WriteLine($"a solid permeable ball instead pulls the field in: {MagneticScalar.FieldInPermeableSphere(50e-6, 20000) * 1e6:0.0} uT inside");
Check(factor < 0.01 && MagneticScalar.Shielding(0.198, 0.2, 1) == 1, "shielding");
```

```text
inside 376.0 nT of 50 uT: reduced 133 times
a solid permeable ball instead pulls the field in: 150.0 uT inside
```

### Answer

Yes, away from currents. A thin shell of high permeability carries the field lines round the hole: the more permeable and thicker, the better.

## Limits

$\mu_r$ is taken constant; real alloys saturate and lose permeability at high frequency, where eddy currents in a good conductor do the shielding instead.

## Exercises

1. Why is $\phi_m$ not single valued without the surface?
2. For large $\mu_r$, how does the factor depend on $\mu_r$?

### Solutions

1. A path round the wire has $\oint\vec H\cdot d\vec l=I$, not zero.
2. As $1/\mu_r$.

## Summary

- $\vec H=-\nabla\phi_m$ where $\vec J=0$.
- A loop's potential is its solid angle.
- Shielding goes as $1/\mu_r$.
