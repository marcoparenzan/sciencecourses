# 4.3 A dielectric sphere in a field

**Question.** What is the field inside a glass bead placed between the plates of a large capacitor?

**You need:** 4.1, 3.4. **You get:** the uniform inner field and the induced dipole.

## The idea

Solve Laplace inside and outside with $l=1$ terms and join them: the potential and the normal component of $\vec D$ are continuous. The field inside turns out **uniform**:

$$E_{in}=\frac{3}{\varepsilon_r+2}\,E_0 \tag{1}$$

Outside, the sphere looks like a dipole of moment $p=4\pi\varepsilon_0a^3\dfrac{\varepsilon_r-1}{\varepsilon_r+2}E_0$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.FieldInSphere(E0, εr)` is (1); `Electrostatics.DipoleField` adds the dipole to the applied field outside.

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

```ndsharp
foreach (var er in new[] { 1.0, 4, 80, 1e9 })
    Console.WriteLine($"eps_r = {er}: E inside / E0 = {Dielectrics.FieldInSphere(1.0, er):0.000000}");
```

```text
eps_r = 1: E inside / E0 = 1.000000
eps_r = 4: E inside / E0 = 0.500000
eps_r = 80: E inside / E0 = 0.036585
eps_r = 1000000000: E inside / E0 = 0.000000
```

## The picture

$\varepsilon_r=6$, radius 1: the lines are drawn into the sphere.

```ndsharp
double a = 1, er = 6;
var p = V(4 * Math.PI * Eps0 * (er - 1) / (er + 2), 0);
Vector3<double> F(Vector3<double> x) =>
    x.Length < a ? V(Dielectrics.FieldInSphere(1.0, er), 0) : V(1, 0) + Electrostatics.DipoleField(p, x);
NewFigure(7, 7);
for (double y = -2.4; y <= 2.41; y += 0.4) FieldLine(F, -2.99, y, 3);
Circle(a, color: "#eb6834", width: 2);
Frame(3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-008-1.png)

## Check

On the surface the normal $D$ and the tangential $E$ agree from both sides.

```ndsharp
var normal = V(Math.Cos(0.7), Math.Sin(0.7));
var outside = F(normal * 1.0000001);
var inside = F(normal * 0.9999999);
Console.WriteLine($"D normal: out {Dot(outside, normal):0.00000}, in {er * Dot(inside, normal):0.00000}");
var tangent = V(-normal.Y, normal.X);
Console.WriteLine($"E tangent: out {Dot(outside, tangent):0.00000}, in {Dot(inside, tangent):0.00000}");
Check(Math.Abs(Dot(outside, normal) - er * Dot(inside, normal)) < 1e-5 && Math.Abs(Dot(outside, tangent) - Dot(inside, tangent)) < 1e-5, "boundary conditions");
```

```text
D normal: out 1.72089, in 1.72089
E tangent: out -0.24158, in -0.24158
```

### Answer

Uniform, and weaker than the applied field by $3/(\varepsilon_r+2)$. For a very large $\varepsilon_r$ it goes to zero and the outside field becomes that of a metal sphere.

## Limits

The applied field must be uniform over the sphere. Only spheres and ellipsoids give a uniform inner field.

## Exercises

1. The field in a spherical **bubble** inside a dielectric?
2. The field in a water droplet ($\varepsilon_r=80$)?

### Solutions

1. $3\varepsilon_rE_0/(2\varepsilon_r+1)$: larger than $E_0$.
2. About $3.7\%$ of $E_0$.

## Summary

- Inside: $3E_0/(\varepsilon_r+2)$, uniform.
- Outside: applied field plus a dipole.
