# 24.6 Rabi oscillations

**Question.** A two-level system is driven slightly off resonance. Can it be flipped completely?

**You need:** 24.3, 24.5. **You get:** how qubits are controlled.

## The picture

```ndsharp
var t = Linspace(0, 4 * PI, 500);
NewFigure(8, 4.5);
foreach (var (delta, color) in new[] { (0.0, Blue), (1.0, Orange), (2.0, Green) })
{
    double w = Sqrt(1 + delta * delta);
    Plot(t, t.Map(s => Pow(Sin(w * s / 2), 2) / (w * w)), color, 2, label: $"detuning {delta} Ω");
}
XLabel("Ω t"); YLabel("probability of flip"); YLim(0, 1.3); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

In the frame turning with the drive, $H = \tfrac12(\Delta Z + \Omega X)$, and from (24.3):

$$p_{0\to1}(t) = \frac{\Omega^2}{\Omega^2+\Delta^2}\sin^2\frac{\sqrt{\Omega^2+\Delta^2}\,t}{2} \tag{1}$$

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var X = ComplexMatrix([0, 1], [1, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
double Flip(double delta, double s) => Pow(Multiply(Expm(Scale(-I * s / 2, Add(Scale(delta, Z), X))), new Complex[] { 1, 0 })[1].Magnitude, 2);
Console.WriteLine($"on resonance at Ω t = pi: {Flip(0, PI):0.####}");
Console.WriteLine($"detuned by Ω, best value: {Flip(1, PI / Sqrt(2)):0.####}");
```

```text
on resonance at Ω t = pi: 1
detuned by Ω, best value: 0.5
```

## Check

```ndsharp
Check(Abs(Flip(0, PI) - 1) < 1e-9 && Abs(Flip(1, PI / Sqrt(2)) - 0.5) < 1e-9, "1 and 1/2");
for (double s = 0; s < 10; s += 0.7) Check(Flip(1, s) <= 0.5 + 1e-9, "never more than a half");
Console.WriteLine("complete only on resonance");
```

```text
complete only on resonance
```

### Answer

No: the flip probability never exceeds $\Omega^2/(\Omega^2+\Delta^2)$.

## Limits

The rotating frame neglects a fast term: valid for weak drives near resonance.

## Exercises

1. A pulse of $\Omega t = \pi/2$ on $|0\rangle$, resonant?
2. Name of the $\Omega t = \pi$ pulse?

### Solutions

1. Equal superposition.
2. A $\pi$ pulse: a NOT gate up to phase.

## Summary

- Drive strength sets the speed; detuning limits the reach.
