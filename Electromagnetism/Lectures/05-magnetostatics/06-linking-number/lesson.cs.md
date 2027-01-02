# 5.6 Ampère's law and topology: linking

**Question.** The circulation of B round a wire does not depend on the shape of the loop. What does it depend on?

**You need:** 5.3. **You get:** Gauss's linking number.

## The idea

$\oint\vec B\cdot d\vec l=\mu_0I\cdot n$, where $n$ counts how many times the loop winds round the current. If the current is itself a closed wire $C'$, Biot–Savart turns this into a double integral that counts how two curves are linked:

$$n=\frac{1}{4\pi}\oint_{C}\oint_{C'}\frac{(\vec r-\vec r')\cdot(d\vec r\times d\vec r')}{|\vec r-\vec r'|^3} \tag{1}$$

It is a whole number, unchanged by any deformation in which the curves do not cross.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.LinkingNumber(a, b)` is (1); `Loops.About(centre, radius, axis)` builds the circles.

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

Two linked circles, the same circles pulled apart, and a large loop that encloses the wire.

```ndsharp
var wire = Loops.About(V(0, 0), 1.0, 2);
var linked = Loops.About(V(1, 0), 0.5, 1);
var larger = Loops.About(V(1.3, 0), 0.9, 1);
var apart = Loops.About(V(3, 0), 0.5, 1);
foreach (var (name, loop) in new[] { ("linked", linked), ("linked, larger", larger), ("apart", apart) })
{
    double n = Magnetostatics.LinkingNumber(loop, wire);
    double ampere = VectorCalculus.LineIntegral(Magnetostatics.BiotSavart(wire, 1.0, 400), loop, 400) / Mu0;
    Console.WriteLine($"{name,-15} linking number {Math.Abs(n):0.000}, circulation / mu0 I {Math.Abs(ampere):0.000}");
    Check(Math.Abs(n - ampere) < 0.01, "Ampere");
}
```

```text
linked          linking number 1.000, circulation / mu0 I 1.000
linked, larger  linking number 1.000, circulation / mu0 I 1.000
apart           linking number 0.000, circulation / mu0 I 0.000
```

### Answer

Only on how many times the loop links the current. Ampère's law is a statement about topology as much as about fields.

## Limits

Linking number zero does not mean that two curves can be separated. The numerical integral is poor when the curves come very close.

## Exercises

1. What is $n$ for a loop that goes twice round the wire?
2. What happens to the sign if one current is reversed?

### Solutions

1. 2.
2. It changes.

## Summary

- The circulation counts windings.
- Gauss's double integral gives the linking number of two curves.
