# 9.1 Retarded potentials and moving charges

**Question.** If news travels at the speed of light, what field does a moving charge make here and now?

**You need:** 7.9. **You get:** the retarded time and the Liénard–Wiechert fields.

## The idea

In the Lorenz gauge the potentials are those of the charges **as they were** when the signal left:

$$t_r=t-\frac{|\vec r-\vec w(t_r)|}{c} \tag{1}$$

For a point charge this gives two terms. One depends on the velocity and falls as $1/r^2$: the Coulomb field carried along. The other needs an **acceleration** and falls as $1/r$: radiation.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.RetardedTime(path, p, t)` solves (1); `LienardWiechert(q, position, velocity, acceleration, p, t)` returns $E$ and $B$; `Trajectories` has ready-made motions.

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

A charge oscillating along $z$ with amplitude 1 cm at 1 GHz.

```ndsharp
var motion = Trajectories.Oscillator(0.01, 2 * Math.PI * 1e9);
var point = V(3, 0, 0);
double t = 20e-9;
double tr = Radiation.RetardedTime(motion.Position, point, t);
Console.WriteLine($"retarded time {tr * 1e9:0.0000} ns, delay {(t - tr) * 1e9:0.0000} ns, distance / c {3 / C0 * 1e9:0.0000} ns");
Check(Math.Abs((t - tr) * C0 - (point - motion.Position(tr)).Length) < 1e-6, "light travel");
```

```text
retarded time 9.9931 ns, delay 10.0069 ns, distance / c 10.0069 ns
```

## Near and far

The largest field across the line of sight over one period, times the distance: constant once radiation dominates.

```ndsharp
foreach (var d in new[] { 0.02, 1.0, 10, 100 })
{
    double largest = 0;
    for (int i = 0; i < 100; i++)
    {
        var (e, b) = Radiation.LienardWiechert(Qe, motion.Position, motion.Velocity, motion.Acceleration, V(d, 0, 0), 1e-6 + i * 1e-11);
        largest = Math.Max(largest, Math.Abs(e.Z));
    }
    Console.WriteLine($"r = {d,5} m: r * E_z = {d * largest:E3} V");
}
```

```text
r =  0.02 m: r * E_z = 2.295E-008 V
r =     1 m: r * E_z = 6.317E-009 V
r =    10 m: r * E_z = 6.324E-009 V
r =   100 m: r * E_z = 6.323E-009 V
```

### Answer

The field set by where the charge was and how it moved at the retarded time. If it was accelerating, part of that field travels away for good.

## Limits

A point charge, whose own field acting back on it is a notorious difficulty and is left out here.

## Exercises

1. For a charge at rest, what are $t_r$ and the two terms?
2. What do we see when we look at a star 10 light years away?

### Solutions

1. $t-r/c$; Coulomb, and nothing else.
2. The star as it was 10 years ago.

## Summary

- Fields are made at the retarded time.
- Acceleration gives a $1/r$ field: radiation.
