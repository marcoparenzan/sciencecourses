# 8.4 Oblique incidence: Snell, Brewster and total reflection

**Question.** Light hits glass at an angle. Why do polarising glasses cut the glare from water?

**You need:** 8.3, 4.2. **You get:** Fresnel's coefficients and the two special angles.

## The idea

Matching the fields on the whole surface at all times forces **Snell's law** $n_1\sin\theta_1=n_2\sin\theta_2$. The amplitudes depend on the polarisation: **s** with $E$ perpendicular to the plane of incidence, **p** with $E$ in it:

$$r_s=\frac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}, \qquad r_p=\frac{n_2\cos\theta_1-n_1\cos\theta_2}{n_2\cos\theta_1+n_1\cos\theta_2} \tag{1}$$

$r_p=0$ at the **Brewster angle** $\tan\theta_B=n_2/n_1$. Going into a thinner medium, beyond $\sin\theta_c=n_2/n_1$ the reflection is total.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Fresnel(θ, n1, n2)` returns $(r_s, r_p, t_s, t_p)$ as complex numbers; `Snell`, `Brewster`, `Critical` give the angles.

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

Reflected intensity from air on water, $n=1.33$.

```ndsharp
var degrees = Linspace(0, 89.9, 300);
NewFigure(8, 4);
Plot(degrees, degrees.Select(d => Math.Pow(Waves.Fresnel(d * Math.PI / 180, 1, 1.33).Rs.Magnitude, 2)).ToArray(), "#2a78d6", 2, label: "s");
Plot(degrees, degrees.Select(d => Math.Pow(Waves.Fresnel(d * Math.PI / 180, 1, 1.33).Rp.Magnitude, 2)).ToArray(), "#eb6834", 2, label: "p");
XLabel("angle of incidence (degrees)"); YLabel("reflected fraction"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

```ndsharp
double brewster = Waves.Brewster(1.0, 1.33), critical = Waves.Critical(1.33, 1.0);
Console.WriteLine($"Brewster angle {brewster * 180 / Math.PI:0.00} degrees, critical angle from water {critical * 180 / Math.PI:0.00} degrees");
var at = Waves.Fresnel(brewster, 1, 1.33);
Console.WriteLine($"at Brewster: R_s = {Math.Pow(at.Rs.Magnitude, 2):0.0000}, R_p = {Math.Pow(at.Rp.Magnitude, 2):0.0000}");
var beyond = Waves.Fresnel(1.0, 1.33, 1);
Console.WriteLine($"1 rad from inside water: |r_s| = {beyond.Rs.Magnitude:0.000}, |r_p| = {beyond.Rp.Magnitude:0.000}");
Check(at.Rp.Magnitude < 1e-12 && Math.Abs(beyond.Rs.Magnitude - 1) < 1e-12, "Brewster and total reflection");
```

```text
Brewster angle 53.06 degrees, critical angle from water 48.75 degrees
at Brewster: R_s = 0.0771, R_p = 0.0000
1 rad from inside water: |r_s| = 1.000, |r_p| = 1.000
```

### Answer

Near the Brewster angle the reflected light is almost entirely s-polarised: a filter that passes the other direction removes the glare.

## Limits

Flat, non-magnetic, lossless media. Beyond the critical angle a field still penetrates about a wavelength (the evanescent wave), used by optical couplers.

## Exercises

1. What fraction does water reflect at normal incidence?
2. The critical angle of glass, $n=1.5$, in air?

### Solutions

1. $((1.33-1)/(1.33+1))^2=0.02$.
2. $41.8^\circ$.

## Summary

- Snell from matching phases, Fresnel from matching fields.
- Brewster: no p reflection. Beyond critical: total reflection.
