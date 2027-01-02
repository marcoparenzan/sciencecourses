# 9.6 Radiation reaction

**Question.** A radiating charge loses energy. Which force takes it away?

**You need:** 9.5. **You get:** the Abraham–Lorentz force, its trouble, and the natural width of a line.

## The idea

Balancing Larmor's power over a periodic motion asks for a force proportional to the **jerk**, Abraham and Lorentz:

$$\vec F_{rad}=\frac{q^2}{6\pi\varepsilon_0c^3}\,\dot{\vec a}=m\tau\,\dot{\vec a}, \qquad \tau=\frac{q^2}{6\pi\varepsilon_0mc^3} \tag{1}$$

Taken literally (1) has solutions that accelerate by themselves. Since $\tau$ is tiny, the jerk is taken from the other forces instead (Landau and Lifshitz): in a magnetic field $\vec a=\vec a_0+\tau\tfrac{q}{m}\,\vec a_0\times\vec B$. A bound electron then rings down with the width $\Gamma=\tau\omega_0^2$. At any speed the power is Liénard's.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`RadiationReaction` has `Time`, `AbrahamLorentz`, `Push` (the reduced equation in a magnetic field), `Lienard`, `DampingRate` and `ResonantCrossSection`.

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

## The numbers

```ndsharp
double tau = RadiationReaction.Time(Qe, Me);
Console.WriteLine($"tau of the electron = {tau:E3} s");
double atom = 2 * Math.PI * C0 / 500e-9;
double width = RadiationReaction.DampingRate(Qe, Me, atom);
Console.WriteLine($"a line at 500 nm: lifetime {1 / width * 1e9:0.0} ns, Q = {atom / width:E2}");
Console.WriteLine($"in 1 T an electron slows by e in {1 / (tau * Math.Pow(Qe / Me, 2)):0.0} s");
```

```text
tau of the electron = 6.266E-024 s
a line at 500 nm: lifetime 11.2 ns, Q = 4.24E+007
in 1 T an electron slows by e in 5.2 s
```

## A spiral

In units with $q=m=1$ and $\tau$ enlarged to make it visible: the circle winds inwards, and the speed falls as $e^{-\tau\omega^2t}$.

```ndsharp
var field = V(0, 0, 10);
var position = V(0, 0.1);
var velocity = V(1, 0);
double enlarged = 2e-3, dt = 1e-2;
var xs = new List<double> { position.X }; var ys = new List<double> { position.Y };
for (int i = 0; i < 600; i++)
{
    (position, velocity) = RadiationReaction.Push(position, velocity, field, 1.0, enlarged, dt);
    xs.Add(position.X); ys.Add(position.Y);
}
NewFigure(5, 5);
Plot(xs.ToArray(), ys.ToArray(), "#2a78d6", 1);
AxisEqual();
ShowFigure();
Console.WriteLine($"speed after 6 s {velocity.Length:0.00000}, expected {Math.Exp(-enlarged * 100 * 6):0.00000}");
Check(Math.Abs(velocity.Length - Math.Exp(-enlarged * 100 * 6)) < 1e-3, "exponential decay");
```

![Figure 1](lesson.cs_images/cell-008-1.png)

```text
speed after 6 s 0.30119, expected 0.30119
```

## The energy balance

Over a period of $x=a\sin\omega t$ the work of (1) is minus the energy Larmor sends out.

```ndsharp
double q = 1e-9, a = 0.1, om = 2e6, period = 2 * Math.PI / om, work = 0, radiated = 0;
for (int i = 0; i < 200; i++)
{
    double t = (i + 0.5) * period / 200;
    var jerk = V(-a * om * om * om * Math.Cos(om * t), 0);
    work += RadiationReaction.AbrahamLorentz(q, jerk).X * a * om * Math.Cos(om * t) * period / 200;
    radiated += Radiation.Larmor(q, -a * om * om * Math.Sin(om * t)) * period / 200;
}
Console.WriteLine($"work of the reaction {work:E6} J");
Console.WriteLine($"radiated             {radiated:E6} J");
Check(Math.Abs(work + radiated) < 1e-9 * radiated, "energy balance");
```

```text
work of the reaction -5.588920E-017 J
radiated             5.588920E-017 J
```

### Answer

The radiation reaction (1), the recoil of the charge's own field. It is very small: it matters for the width of atomic lines and for electrons in strong fields.

## Limits

Classical theory stops well before the times $\tau$: below the Compton wavelength quantum electrodynamics takes over. The runaway solutions of (1) are a sign of it.

## Exercises

1. Why is there no reaction force on a uniformly accelerated charge in (1)?
2. How does the lifetime of a line depend on its wavelength?

### Solutions

1. Its jerk is zero, although it radiates: the balance holds over periodic motions, not instant by instant.
2. As $\lambda^2$.

## Summary

- $\vec F_{rad}=m\tau\dot{\vec a}$, with $\tau\approx6\times10^{-24}$ s for the electron.
- Use it as a small correction (Landau–Lifshitz).
- $\Gamma=\tau\omega_0^2$ is the natural width.
