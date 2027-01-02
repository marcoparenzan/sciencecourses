# 8.7 Waveguides

**Question.** Can a wave travel inside a hollow metal pipe, with no second conductor?

**You need:** 8.2, 4.2. **You get:** modes and cut-off.

## The idea

On a perfect conductor the tangential $E$ vanishes. In a rectangular pipe $a\times b$ this allows only certain patterns across it, the **modes** $(m,n)$. Each travels only above its **cut-off**

$$f_{mn}=\frac c2\sqrt{\left(\frac ma\right)^2+\left(\frac nb\right)^2} \tag{1}$$

with guide wavelength $\lambda_g=c/f\sqrt{1-(f_c/f)^2}$ and group speed $c\sqrt{1-(f_c/f)^2}$. The lowest, TE10, has $E_y\propto\sin(\pi x/a)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waveguides.Cutoff`, `GuideWavelength`, `GroupSpeed` and `Te10`.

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

The WR-90 guide of microwave laboratories, 22.86 mm by 10.16 mm.

```ndsharp
double a = 0.02286, b = 0.01016;
foreach (var (m, n) in new[] { (1, 0), (2, 0), (0, 1), (1, 1) })
    Console.WriteLine($"mode ({m},{n}): cut-off {Waveguides.Cutoff(m, n, a, b) / 1e9:0.00} GHz");
double fc = Waveguides.Cutoff(1, 0, a, b);
Console.WriteLine($"at 10 GHz: guide wavelength {Waveguides.GuideWavelength(10e9, fc) * 1000:0.0} mm (in free space {Waves.Wavelength(10e9) * 1000:0.0} mm), group speed {Waveguides.GroupSpeed(10e9, fc) / C0:0.000} c");
```

```text
mode (1,0): cut-off 6.56 GHz
mode (2,0): cut-off 13.11 GHz
mode (0,1): cut-off 14.75 GHz
mode (1,1): cut-off 16.15 GHz
at 10 GHz: guide wavelength 39.7 mm (in free space 30.0 mm), group speed 0.755 c
```

## The picture

The TE10 field seen from above.

```ndsharp
var across = Linspace(0, a, 30);
var along = Linspace(0, 0.12, 120);
var z = across.Select(x => along.Select(s => Waveguides.Te10(x, s, 0.0, a, 10e9)).ToArray()).ToArray();
NewFigure(10, 4);
Contour(along, across, z, [-0.75, -0.5, -0.25, 0.25, 0.5, 0.75], "#2a78d6");
XLabel("z (m)"); YLabel("x (m)");
ShowFigure();
Check(Math.Abs(Waveguides.Te10(0.0, 0.03, 0.0, a, 10e9)) < 1e-12 && Math.Abs(Waveguides.Te10(a, 0.03, 0.0, a, 10e9)) < 1e-12, "zero on the walls");
```

![Figure 1](lesson.cs_images/cell-008-1.png)

### Answer

Yes, above the cut-off of a mode. A single conductor cannot carry a static-like (TEM) wave, but its modes carry microwaves with little loss.

## Limits

Perfectly conducting walls. Real ones dissipate a little. Between 6.6 and 13 GHz only one mode travels in this guide, which is how it is used.

## Exercises

1. What happens below cut-off?
2. Why choose $b$ about half of $a$?

### Solutions

1. The field decays along the guide.
2. To keep the next modes far away while carrying as much power as possible.

## Summary

- Modes $(m,n)$ with a cut-off frequency.
- Only the lowest travels in the useful band.
