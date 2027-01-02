# 4.6 The vacuum diode: current limited by its own charge

**Question.** Electrons boil off a hot plate towards a positive one. Why is the current not proportional to the voltage?

**You need:** 2.5, 7.4. **You get:** the Child-Langmuir law.

## The idea

The electrons in flight are a charge cloud that weakens the field at the cathode. The current grows until that field is zero. Three equations hold together: Poisson $V''=-\rho/\varepsilon_0$, energy $\tfrac12mv^2=eV$, and a steady current $J=\rho v$. Their solution is $V=V_a(x/d)^{4/3}$ and

$$J=\frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{m}}\,\frac{V_a^{3/2}}{d^2} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.ChildLangmuir(V, d)` is (1).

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

The potential in a diode with and without the space charge.

```ndsharp
var x = Linspace(0, 1, 101);
NewFigure(8, 4);
Plot(x, x, "#8c8c8c", 2, "--", "empty gap");
Plot(x, x.Select(s => Math.Pow(s, 4.0 / 3)).ToArray(), "#2a78d6", 2, label: "with space charge");
XLabel("x / d"); YLabel("V / Va"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

A gap of 5 mm.

```ndsharp
foreach (var volts in new[] { 10.0, 40, 160 })
    Console.WriteLine($"{volts,4} V: J = {Conduction.ChildLangmuir(volts, 5e-3):0.00} A/m2");
```

```text
  10 V: J = 2.95 A/m2
  40 V: J = 23.62 A/m2
 160 V: J = 188.94 A/m2
```

## Check

Put the solution back: $\rho=J/v$ must equal $-\varepsilon_0V''$ (with the sign of the electron).

```ndsharp
double Va = 100, d = 5e-3, J = Conduction.ChildLangmuir(Va, d), h = 1e-6;
double Potential(double s) => Va * Math.Pow(s / d, 4.0 / 3);
foreach (var s in new[] { 0.2 * d, 0.5 * d, 0.9 * d })
{
    double second = (Potential(s + h) - 2 * Potential(s) + Potential(s - h)) / (h * h);
    double density = J / Math.Sqrt(2 * Qe * Potential(s) / Me);
    Console.WriteLine($"x/d = {s / d:0.0}: eps0 V'' = {Eps0 * second:E4}, J / v = {density:E4}");
    Check(Math.Abs(Eps0 * second / density - 1) < 1e-4, "Poisson");
}
```

```text
x/d = 0.2: eps0 V'' = 4.6026E-005, J / v = 4.6026E-005
x/d = 0.5: eps0 V'' = 2.4987E-005, J / v = 2.4987E-005
x/d = 0.9: eps0 V'' = 1.6886E-005, J / v = 1.6886E-005
```

### Answer

The electrons already on their way push back those at the cathode: $J\propto V^{3/2}/d^2$, not Ohm's law.

## Limits

Plane electrodes, electrons leaving at rest, a cathode that can always give more. At low temperature the emission itself limits the current.

## Exercises

1. By how much does $J$ grow if $V_a$ is multiplied by 4?
2. Where are the electrons densest?

### Solutions

1. By 8.
2. At the cathode, where they are slowest.

## Summary

- Space charge makes the potential $x^{4/3}$.
- $J\propto V^{3/2}/d^2$.
