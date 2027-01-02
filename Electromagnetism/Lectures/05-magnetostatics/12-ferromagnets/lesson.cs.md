# 5.12 Ferromagnetism: a field that remembers

**Question.** How can iron stay magnetised with no current at all?

**You need:** 5.11. **You get:** Weiss's model, the Curie temperature and hysteresis.

## The idea

Weiss: each atomic dipole feels the applied field **plus a field made by the others**, proportional to the magnetisation. For two orientations, in reduced units,

$$m=\tanh\frac{m+h}{t}, \qquad t=\frac{T}{T_C} \tag{1}$$

For $t<1$ there is a solution with $m\ne0$ even at $h=0$: spontaneous magnetisation. Which one is found depends on the history.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMatter.Weiss(h, t, start)` solves (1) by iteration from a starting magnetisation.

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

## Spontaneous magnetisation

```ndsharp
var t = Linspace(0.05, 1.3, 126);
NewFigure(8, 4);
Plot(t, t.Select(s => MagneticMatter.Weiss(0.0, s, 1.0, 3000)).ToArray(), "#2a78d6", 2);
XLabel("T / Tc"); YLabel("m at h = 0");
ShowFigure();
Check(MagneticMatter.Weiss(0.0, 0.5, 1.0) > 0.9 && MagneticMatter.Weiss(0.0, 1.2, 1.0) < 1e-6, "Curie temperature");
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## The hysteresis loop

Change $h$ up and down, starting each step from the last magnetisation.

```ndsharp
var up = Linspace(-0.6, 0.6, 121);
var down = up.Reverse().ToArray();
double m = -1;
var rising = up.Select(h => m = MagneticMatter.Weiss(h, 0.6, m)).ToArray();
var falling = down.Select(h => m = MagneticMatter.Weiss(h, 0.6, m)).ToArray();
NewFigure(8, 5);
Plot(up, rising, "#2a78d6", 2, label: "h rising");
Plot(down, falling, "#eb6834", 2, label: "h falling");
XLabel("h"); YLabel("m"); Legend("lower right");
ShowFigure();
Console.WriteLine($"at h = 0: rising {rising[60]:0.000}, falling {falling[60]:0.000}");
```

![Figure 2](lesson.cs_images/cell-008-1.png)

```text
at h = 0: rising -0.907, falling 0.907
```

### Answer

The dipoles hold each other in line. Below the Curie temperature two opposite states are stable, and only a reverse field strong enough flips one into the other.

## Limits

A mean field model: real iron splits into domains, and its loop is set by how domain walls move. The force between dipoles is quantum mechanical, not magnetic.

## Exercises

1. What is the area of the loop?
2. Which material for a transformer: wide or narrow loop?

### Solutions

1. Proportional to the energy lost in each cycle.
2. Narrow.

## Summary

- A field from the neighbours gives spontaneous magnetisation below $T_C$.
- The state depends on the history: hysteresis.
