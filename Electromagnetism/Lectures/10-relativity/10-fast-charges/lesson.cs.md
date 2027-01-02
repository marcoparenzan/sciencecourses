# 10.10 A charge at nearly the speed of light

**Question.** Keep pushing an electron: what happens to its speed?

**You need:** 10.3, 7.4. **You get:** the relativistic motion in electric and magnetic fields.

## The idea

The Lorentz force holds with the relativistic momentum:

$$\frac{d}{dt}(\gamma m\vec v)=q(\vec E+\vec v\times\vec B) \tag{1}$$

A constant force gives $v=at/\sqrt{1+(at/c)^2}$. In a magnetic field the radius is $r=\gamma mv/qB$ and the frequency $qB/\gamma m$ falls as the energy grows.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Push(r, u, E, B, q/m, dt)` steps $u=\gamma v$; `ConstantForceSpeed` is the exact law.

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

An electron in a field of 1 MV/m, followed for 10 ns.

```ndsharp
double a = Qe * 1e6 / Me;
var t = Linspace(0, 10e-9, 201);
NewFigure(8, 4);
Plot(t.Select(s => s * 1e9).ToArray(), t.Select(s => a * s / C0).ToArray(), "#8c8c8c", 2, "--", "Newton");
Plot(t.Select(s => s * 1e9).ToArray(), t.Select(s => Relativity.ConstantForceSpeed(a, s) / C0).ToArray(), "#2a78d6", 2, label: "relativity");
XLabel("t (ns)"); YLabel("v / c"); YLim(0, 2); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Check

The numerical push against the exact law, and a turn in a magnetic field where the speed must not change.

```ndsharp
var r = V(0, 0); var u = V(0, 0);
double dt = 1e-11;
for (int i = 0; i < 1000; i++) (r, u) = Relativity.Push(r, u, V(1e6, 0), V(0, 0), a / 1e6, dt);
double speed = u.X / Math.Sqrt(1 + Dot(u, u) / (C0 * C0));
Console.WriteLine($"stepped {speed / C0:0.000000} c, exact {Relativity.ConstantForceSpeed(a, 10e-9) / C0:0.000000} c");
var w = V(3 * C0, 0); var x = V(0, 0);
for (int i = 0; i < 1000; i++) (x, w) = Relativity.Push(x, w, V(0, 0), V(0, 0, 0.1), Qe / Me, 1e-12);
Console.WriteLine($"in B: |gamma v| / c = {w.Length / C0:0.000000}");
Check(Math.Abs(speed / Relativity.ConstantForceSpeed(a, 10e-9) - 1) < 1e-6 && Math.Abs(w.Length / C0 - 3) < 1e-12, "relativistic push");
```

```text
stepped 0.985782 c, exact 0.985782 c
in B: |gamma v| / c = 3.000000
```

### Answer

It creeps towards $c$ and never gets there; the energy and the momentum keep growing.

## Limits

Given external fields; the radiation of the accelerated charge and its reaction are left out (9.5).

## Exercises

1. Why does a cyclotron fail at high energy?
2. The radius of a 1 GeV electron in 1 T?

### Solutions

1. The frequency drops as $\gamma$ grows.
2. About $p/eB\approx3.3$ m.

## Summary

- $d(\gamma m\vec v)/dt=q(\vec E+\vec v\times\vec B)$.
- Speed saturates at $c$, momentum does not.
