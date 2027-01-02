# 5.10 Forces and torques on currents

**Question.** Two wires carry current. Do they attract or repel, and how does a motor turn?

**You need:** 5.1, 5.7. **You get:** force between wires and torque on a loop.

## The idea

A piece of wire in a field is pushed with $d\vec F=I\,d\vec l\times\vec B$. Parallel wires with currents the same way attract, per metre:

$$\frac FL=\frac{\mu_0I_1I_2}{2\pi d} \tag{1}$$

A closed loop in a uniform field feels no net force but a torque $\vec\tau=\vec m\times\vec B$, which turns its moment along the field.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.Force(wire, I, B)`, `Torque(wire, I, B)` and `ParallelWires(i1, i2, d)`.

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

100 A in two wires 10 cm apart. Then the same by integrating $I\,d\vec l\times\vec B$ over one metre of the second wire.

```ndsharp
var field = Fields.WireAlongZ(100.0);
var second = Curves.Segment(V(0.1, 0, 0), V(0.1, 0, 1));
var force = Magnetostatics.Force(second, 100.0, field);
Console.WriteLine($"formula {Magnetostatics.ParallelWires(100.0, 100.0, 0.1) * 1000:0.000} mN/m, integral F_x = {force.X * 1000:0.000} mN (towards the first wire)");
Check(Math.Abs(force.X + Magnetostatics.ParallelWires(100.0, 100.0, 0.1)) < 1e-9, "attraction");
```

```text
formula 20.000 mN/m, integral F_x = -20.000 mN (towards the first wire)
```

## The motor

A rectangle 10 cm by 5 cm with 3 A, tilted in a field of 0.5 T along $z$.

```ndsharp
var B = Fields.Uniform(V(0, 0, 0.5));
foreach (var degrees in new[] { 0, 30, 90 })
{
    var loop = Loops.Rectangle(0.1, 0.05, degrees * Math.PI / 180);
    var torque = Magnetostatics.Torque(loop, 3.0, B);
    var net = Magnetostatics.Force(loop, 3.0, B);
    double expected = 3 * 0.005 * 0.5 * Math.Sin(degrees * Math.PI / 180);
    Console.WriteLine($"tilt {degrees,2}: torque {torque.Length * 1000:0.000} mN m, m B sin = {expected * 1000:0.000}, net force {net.Length:0.000} N");
    Check(Math.Abs(torque.Length - expected) < 1e-6, "m x B");
}
```

```text
tilt  0: torque 0.000 mN m, m B sin = 0.000, net force 0.000 N
tilt 30: torque 3.750 mN m, m B sin = 3.750, net force 0.000 N
tilt 90: torque 7.500 mN m, m B sin = 7.500, net force 0.000 N
```

### Answer

Parallel currents attract, opposite ones repel. A loop in a field is twisted until its moment lines up: switch the current at the right moment and it keeps turning.

## Limits

The field of the loop itself is left out: it pushes only on itself and sums to zero for the whole rigid loop.

## Exercises

1. The energy of a dipole in a field?
2. Is there a net force in a non-uniform field?

### Solutions

1. $-\vec m\cdot\vec B$.
2. Yes, $\nabla(\vec m\cdot\vec B)$.

## Summary

- $d\vec F=I\,d\vec l\times\vec B$.
- $\vec\tau=\vec m\times\vec B$.
