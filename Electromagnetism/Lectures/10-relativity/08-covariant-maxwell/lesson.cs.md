# 10.8 Maxwell's equations in four dimensions

**Question.** Do the four equations keep their form in a moving frame?

**You need:** 10.6, 7.3. **You get:** two tensor equations, and a numerical test of invariance.

## The idea

With $J^\mu=(c\rho,\vec J)$ the four equations become two:

$$\partial_\mu F^{\mu\nu}=\mu_0J^\nu, \qquad \partial_{[\lambda}F_{\mu\nu]}=0 \tag{1}$$

Both sides are tensors, so the equations hold in every frame. Charge conservation is $\partial_\mu J^\mu=0$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Boost` and `BoostFields` move points and fields; `Maxwell.Residuals` says whether the moved fields still solve the equations.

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

Take a plane wave, see it from a frame at $0.6c$, and test the four equations there. In that frame the point $(t',x')$ is the boost backwards of $(t,x)$, and the fields are the boosted ones.

```ndsharp
var wave = Fields.PlaneWave(1.0, 2.0);
(Vector3<double> E, Vector3<double> B) Moving(Vector3<double> p, double t)
{
    var lab = Relativity.Boost(new FourVector<double>(C0 * t, p.X, p.Y, p.Z), -0.6);
    var q = V(lab.X, lab.Y, lab.Z);
    return Relativity.BoostFields(wave.E(q, lab.T0 / C0), wave.B(q, lab.T0 / C0), 0.6);
}
double dx = 1e-5, dt = dx / C0;
var r = Maxwell.Residuals((p, t) => Moving(p, t).E, (p, t) => Moving(p, t).B, 0.0, V(0, 0), V(0.3, 0.2), 1e-9, dx, dt);
Console.WriteLine($"div E {Math.Abs(r.GaussE):0.000000}, div B {Math.Abs(r.GaussB):0.000000}, Faraday {r.Faraday.Length:0.000000}, c Ampere {r.Ampere.Length * C0:0.000000}");
Check(r.Faraday.Length < 1e-6 && r.Ampere.Length * C0 < 1e-5, "still a solution");
```

```text
div E 0.000000, div B 0.000000, Faraday 0.000000, c Ampere 0.000000
```

The moving observer sees a different frequency and amplitude (Doppler): both are multiplied by $\gamma(1-\beta)$.

```ndsharp
var seen = Moving(V(0, 0), 0);
Console.WriteLine($"amplitude {seen.E.Y:0.000000}, gamma (1 - beta) = {Relativity.Gamma(0.6) * 0.4:0.000000}");
```

```text
amplitude 0.500000, gamma (1 - beta) = 0.500000
```

### Answer

Yes, exactly. Maxwell's theory was already relativistic: it was mechanics that had to change.

## Limits

Flat space-time. The numerical test checks one wave at one point; the general proof is the tensor form of (1).

## Exercises

1. Which two Maxwell equations are the inhomogeneous ones?
2. What is $\partial_\mu J^\mu=0$ in three-dimensional form?

### Solutions

1. Gauss and Ampère–Maxwell.
2. The continuity equation.

## Summary

- $\partial_\mu F^{\mu\nu}=\mu_0J^\nu$ and the identity.
- Same form in every inertial frame.
