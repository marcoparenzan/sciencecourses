# 2.1 Coulomb's law

**Question.** Two charges push or pull each other. By how much, and how does it compare with gravity?

**You need:** 1.1. **You get:** the inverse square law and the size of the electric force.

## The idea

Two point charges at rest, a distance $r$ apart:

$$\vec F = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1q_2}{r^2}\,\hat r \tag{1}$$

Like charges repel, unlike charges attract. $\varepsilon_0 = 8.854\times10^{-12}$ F/m, so $K = 1/4\pi\varepsilon_0 \approx 8.99\times10^9$ N m²/C². The force on charge 2 is $q_2\vec E$, where $\vec E = Kq_1\hat r/r^2$ is the field of charge 1.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Force(on, by)` is (1) for two `PointCharge<T>`; `EmConstants<T>` holds the constants in any number type.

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

Two charges of $1\,\mu$C: the force against the distance.

```ndsharp
var r = Linspace(0.05, 0.5, 91);
double Push(double d) => Electrostatics.Force(new PointCharge<double>(1e-6, V(d, 0)), new PointCharge<double>(1e-6, V(0, 0))).X;
NewFigure(7, 4);
Plot(r, r.Select(Push).ToArray(), "#2a78d6", 2);
XLabel("distance (m)"); YLabel("force (N)"); Title("1 uC and 1 uC");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

Doubling the distance divides the force by four.

```ndsharp
foreach (var d in new[] { 0.1, 0.2, 0.4 })
    Console.WriteLine($"r = {d} m: F = {Push(d):0.0000} N");
```

```text
r = 0.1 m: F = 0.8988 N
r = 0.2 m: F = 0.2247 N
r = 0.4 m: F = 0.0562 N
```

## Check

Electron and proton: the electric force over the gravitational one, $\dfrac{Ke^2}{G m_e m_p}$. The distance cancels. The denominator is about $10^{-67}$: not every number type can hold it.

```ndsharp
static void Ratio<T>() where T : IFloatingPointIeee754<T>
{
    T e = EmConstants<T>.ElementaryCharge;
    T electric = EmConstants<T>.Coulomb * e * e, gravity = EmConstants<T>.G * EmConstants<T>.ElectronMass * EmConstants<T>.ProtonMass;
    Console.WriteLine($"{typeof(T).Name,-9} gravity term {double.CreateChecked(gravity):E2}, ratio {double.CreateChecked(electric / gravity):E4}");
}
Ratio<float>(); Ratio<double>(); Ratio<Decimal32>(); Ratio<Decimal64>();
double ratio = K * Qe * Qe / (EmConstants<double>.G * Me * Mp);
Check(ratio > 2.2e39 && ratio < 2.3e39, "about 2.27e39");
```

```text
Single    gravity term 0.00E+000, ratio Infinity
Double    gravity term 1.02E-067, ratio 2.2687E+039
Decimal32 gravity term 1.02E-067, ratio 2.2687E+039
Decimal64 gravity term 1.02E-067, ratio 2.2687E+039
```

### Answer

The force follows (1): it falls with the square of the distance. Between an electron and a proton it is about $2.3\times10^{39}$ times the gravitational force. We do not notice it because matter is almost exactly neutral. In `float` the gravitational term becomes zero: the choice of number type matters.

## Limits

(1) holds for charges **at rest**, small compared with their distance. Moving charges also make magnetic fields, and changes travel at the speed of light (part 10).

## Exercises

1. Force between $+2$ nC and $-2$ nC at 1 cm?
2. What distance halves the force of two charges 10 cm apart?

### Solutions

1. $K\cdot 4\times10^{-18}/10^{-4} \approx 3.6\times10^{-4}$ N, attractive.
2. $10\sqrt2 \approx 14.1$ cm.

## Summary

- $F = Kq_1q_2/r^2$, along the line joining the charges.
- The electric force dwarfs gravity; neutrality hides it.
