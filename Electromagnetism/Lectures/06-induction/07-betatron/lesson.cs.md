# 6.7 The betatron

**Question.** A changing magnetic flux makes a circular electric field. Can it accelerate electrons while the same field keeps them on a fixed circle?

**You need:** 6.2, 7.4. **You get:** the two-to-one condition.

## The idea

On a circle of radius $R$ the induced field is $E=\dfrac{1}{2\pi R}\dfrac{d\Phi}{dt}$, so the momentum grows as $p=e\,\Delta\Phi/2\pi R$. To stay on the circle one needs $p=eB_{orbit}R$. Both hold when

$$B_{orbit}=\tfrac12\,\bar B_{inside} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.BetatronMomentum(e, B, R)` is $eBR$; `Induction.InducedField` is $E$; `ChargeDynamics.Boris` moves the charge.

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

Dimensionless units, $e=m=1$, $R=1$. The field at the orbit grows from 1 at a rate $b'$, the mean field inside at the rate $2b'$ (condition 1), or equal to $b'$ (condition broken).

```ndsharp
(double[] X, double[] Y, double Radius) Run(double ratio, int steps = 20000)
{
    double rate = 0.02, dt = 0.01;
    var r = V(1, 0); var v = V(0, -1);
    var xs = new double[steps]; var ys = new double[steps];
    for (int i = 0; i < steps; i++)
    {
        var e = Induction.InducedField(ratio * rate, 10.0, r);
        var b = V(0, 0, 1 + rate * i * dt);
        (r, v) = ChargeDynamics.Boris(r, v, e, b, 1.0, dt);
        xs[i] = r.X; ys[i] = r.Y;
    }
    return (xs, ys, r.Length);
}
var good = Run(2);
var bad = Run(1);
NewFigure(6, 6);
Plot(bad.X, bad.Y, "#eb6834", 1, label: "1 : 1");
Plot(good.X, good.Y, "#2a78d6", 2, label: "2 : 1");
AxisEqual(); Legend("upper right");
ShowFigure();
Console.WriteLine($"radius after 200 time units: 2:1 -> {good.Radius:0.000}, 1:1 -> {bad.Radius:0.000}");
Check(Math.Abs(good.Radius - 1) < 0.05 && Math.Abs(bad.Radius - 1) > 0.2, "betatron condition");
```

![Figure 1](lesson.cs_images/cell-006-1.png)

```text
radius after 200 time units: 2:1 -> 1.000, 1:1 -> 0.447
```

### Answer

Yes, if the field on the orbit is half the mean field inside it. Then the electron gains momentum exactly as fast as the orbit needs.

## Limits

At speeds near $c$ the accelerated charge radiates (9.5), which limits the energy. Stability about the orbit needs a field that falls slowly with radius.

## Exercises

1. The momentum at $R=0.5$ m and $B=0.4$ T?
2. Why not accelerate for ever?

### Solutions

1. $eBR=3.2\times10^{-20}$ kg m/s.
2. The flux cannot grow without limit: iron saturates.

## Summary

- $dp/dt=eE$ from Faraday, $p=eBR$ from the orbit.
- Both together: $B_{orbit}=\bar B/2$.
