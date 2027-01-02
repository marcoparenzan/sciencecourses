# 6.3 Lenz's rule and inductance

**Question.** A coil resists changes of its current. Where does that come from?

**You need:** 5.3, 6.1. **You get:** the inductance of a solenoid and the RL transient.

## The idea

The current of a coil makes a flux through the coil itself, proportional to the current: $N\Phi = LI$. By Faraday a changing current induces

$$\mathcal E = -L\,\frac{dI}{dt} \tag{1}$$

against the change (Lenz). $L$ is the **inductance**. For a long solenoid ($N$ turns, length $l$, section $A$), $B=\mu_0NI/l$ gives $L=\mu_0N^2A/l$. A source $V$ with a resistor and a coil obeys $V = RI + L\,dI/dt$, so

$$I(t) = \frac VR\left(1-e^{-t/\tau}\right),\qquad\tau = \frac LR \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.SolenoidInductance(turns, area, length)` is $L$; `Induction.RlCurrent` is (2).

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

1000 turns, 20 cm long, 2 cm radius, in series with 10 Ω, connected to 5 V.

```ndsharp
double len = 0.2, area = Math.PI * 0.02 * 0.02, R = 10, volts = 5;
double L = Induction.SolenoidInductance(1000, area, len), tau = L / R;
var t = Linspace(0, 5 * tau, 101);
NewFigure(8, 4);
Plot(t.Select(s => s * 1e3).ToArray(), t.Select(s => Induction.RlCurrent(volts, R, L, s)).ToArray(), "#2a78d6", 2, label: "current (A)");
Plot(t.Select(s => s * 1e3).ToArray(), t.Select(s => volts * Math.Exp(-s / tau) / 10).ToArray(), "#eb6834", 2, label: "coil voltage (V) / 10");
XLabel("time (ms)"); Legend("center right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-006-1.png)

## Compute

The inductance and the time constant.

```ndsharp
Console.WriteLine($"L = {L * 1e3:0.000} mH, tau = {tau * 1e3:0.000} ms");
Console.WriteLine($"current after one tau: {Induction.RlCurrent(volts, R, L, tau):0.0000} A of {volts / R} A");
```

```text
L = 7.896 mH, tau = 0.790 ms
current after one tau: 0.3161 A of 0.5 A
```

## Check

Solve $L\,dI/dt = V - RI$ step by step (the midpoint method) and compare with (2) at $t=\tau$.

```ndsharp
int n = 1000;
double h = tau / n, current = 0;
for (int i = 0; i < n; i++)
{
    double half = current + h / 2 * (volts - R * current) / L;
    current += h * (volts - R * half) / L;
}
Console.WriteLine($"stepped {current:0.000000} A, formula {Induction.RlCurrent(volts, R, L, tau):0.000000} A");
Check(Math.Abs(current - Induction.RlCurrent(volts, R, L, tau)) < 1e-6, "RL transient");
```

```text
stepped 0.316060 A, formula 0.316060 A
```

### Answer

The coil's own changing flux induces a voltage against the change, $-L\,dI/dt$. At the first instant it equals the source and no current flows; then the current grows with time constant $L/R$. Interrupting the current quickly makes $dI/dt$ huge, and so the voltage.

## Limits

The long solenoid formula overestimates a short coil. An iron core multiplies $L$ but saturates.

## Exercises

1. How does $L$ change if the turns are doubled in the same length?
2. Why do relay coils carry a diode in parallel?

### Solutions

1. Four times.
2. It gives the current a path when the switch opens, avoiding a voltage spike.

## Summary

- $L = N\Phi/I$, $\mathcal E=-L\,dI/dt$.
- RL time constant $L/R$.
