# 7.6 Energy stored in the fields

**Question.** A charged capacitor and a coil with current hold energy. Where is it?

**You need:** 2.4, 5.3, 6.3. **You get:** the energy densities of the two fields.

## The idea

The energy can be counted in the fields themselves, per unit volume:

$$u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0} \tag{1}$$

Integrated over space it gives the familiar $CV^2/2$ of a capacitor and $LI^2/2$ of a coil.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.Density(E, B)` is (1); `Capacitance.Coaxial` and `Induction.CoaxialInductance` are $C\'$ and $L\'$.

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

A coaxial cable, inner radius 1 mm, outer 3 mm, carrying 1 A and held at 10 V: energy per metre in each shell of radius $r$. Both fall as $1/r$. The electric energy is much smaller here, so it is drawn twenty times larger.

```ndsharp
double a = 1e-3, b = 3e-3, volts = 10, current = 1;
Vector3<double> EAt(double r) => V(volts / (r * Math.Log(b / a)), 0);
Vector3<double> BAt(double r) => Magnetostatics.WireField(current, V(r, 0));
var radius = Linspace(a, b, 101);
NewFigure(8, 4);
Plot(radius.Select(r => r * 1000).ToArray(), radius.Select(r => FieldEnergy.Density(EAt(r), V(0, 0)) * 2 * Math.PI * r * 1e6 * 20).ToArray(), "#2a78d6", 2, label: "electric x 20");
Plot(radius.Select(r => r * 1000).ToArray(), radius.Select(r => FieldEnergy.Density(V(0, 0), BAt(r)) * 2 * Math.PI * r * 1e6).ToArray(), "#eb6834", 2, label: "magnetic");
XLabel("radius (mm)"); YLabel("uJ per metre of cable and of radius"); YLim(0, 120); Legend();
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Add the shells. Then compare with $C'V^2/2$ and $L'I^2/2$, where per metre $C' = 2\pi\varepsilon_0/\ln(b/a)$ and $L' = \mu_0\ln(b/a)/2\pi$.

```ndsharp
int n = 2000;
double h = (b - a) / n, electric = 0, magnetic = 0;
for (int i = 0; i < n; i++)
{
    double r = a + (i + 0.5) * h;
    electric += FieldEnergy.Density(EAt(r), V(0, 0)) * 2 * Math.PI * r * h;
    magnetic += FieldEnergy.Density(V(0, 0), BAt(r)) * 2 * Math.PI * r * h;
}
double capacitance = Capacitance.Coaxial(a, b), inductance = Induction.CoaxialInductance(a, b);
Console.WriteLine($"electric: fields {electric * 1e9:0.0000} nJ/m, C V^2 / 2 = {capacitance * volts * volts / 2 * 1e9:0.0000} nJ/m");
Console.WriteLine($"magnetic: fields {magnetic * 1e9:0.0000} nJ/m, L I^2 / 2 = {inductance * current * current / 2 * 1e9:0.0000} nJ/m");
```

```text
electric: fields 2.5319 nJ/m, C V^2 / 2 = 2.5319 nJ/m
magnetic: fields 109.8612 nJ/m, L I^2 / 2 = 109.8612 nJ/m
```

## Check

The two ways of counting agree.

```ndsharp
Check(Math.Abs(electric / (capacitance * 50) - 1) < 1e-6 && Math.Abs(magnetic / (inductance / 2) - 1) < 1e-6, "field energy");
Console.WriteLine("both agree");
```

```text
both agree
```

### Answer

In the space where the fields are, with density (1). Counting it there gives the same totals as the circuit formulas, and it keeps making sense for waves, where there is no capacitor to hold it.

## Limits

Inside materials part of the energy goes into polarising them, and the formulas use $\vec D$ and $\vec H$. The energy of a point charge counted this way is infinite.

## Exercises

1. Energy density of a 1 T field?
2. And of $3\times10^6$ V/m, where air breaks down?

### Solutions

1. $1/2\mu_0 \approx 398$ kJ/m³.
2. $\approx 40$ J/m³: magnetic storage is far denser.

## Summary

- $u=\varepsilon_0E^2/2+B^2/2\mu_0$.
- Its integral is $CV^2/2$, $LI^2/2$.
