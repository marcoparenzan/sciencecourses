# 23.7 Expectation and variance

**Question.** What is the average of $Z$ over many measurements of $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$, and how much do results scatter?

**You need:** 23.6, 16.3. **You get:** averages as quadratic forms.

## The picture

```ndsharp
var th = Linspace(0, 180, 181);
var mean = th.Map(d => Cos(Radians(d)));
var spread = th.Map(d => Abs(Sin(Radians(d))));
NewFigure(8, 4.5);
FillBetween(th, mean.Map(spread, (m, s) => m - s), mean.Map(spread, (m, s) => m + s), Blue, 0.2);
Plot(th, mean, Blue, 2, label: "<Z> with ± one standard deviation");
XLabel("θ, degrees"); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\langle A\rangle = \langle\psi|A|\psi\rangle, \qquad \Delta A^2 = \langle A^2\rangle - \langle A\rangle^2 \tag{1}$$

The variance is zero exactly on the eigenvectors. For $Z$: $\langle Z\rangle = \cos\theta$, $\Delta Z = |\sin\theta|$.

## Compute

```ndsharp
var Z = ComplexMatrix([1, 0], [0, -1]);
double t = Radians(60);
Complex[] psi = [Cos(t / 2), Sin(t / 2)];
double m1 = Inner(psi, Multiply(Z, psi)).Real;
double m2 = Inner(psi, Multiply(Multiply(Z, Z), psi)).Real;
Console.WriteLine($"<Z> = {m1:0.####}, ΔZ = {Sqrt(m2 - m1 * m1):0.####}");
Seed(11);
var shots = Arange(20000).Map(_ => Rand() < Pow(psi[0].Magnitude, 2) ? 1.0 : -1.0);
Console.WriteLine($"sampled: mean {shots.Average():0.###}, deviation {Std(shots):0.###}");
```

```text
<Z> = 0.5, ΔZ = 0.866
sampled: mean 0.506, deviation 0.863
```

## Check

```ndsharp
Check(Abs(m1 - 0.5) < 1e-12 && Abs(Sqrt(m2 - m1 * m1) - Sqrt(3) / 2) < 1e-12, "formulae");
Check(Abs(shots.Average() - m1) < 0.02, "sampling agrees");
Console.WriteLine("mean cos θ");
```

```text
mean cos θ
```

### Answer

The average is $\cos\theta$, the standard deviation $|\sin\theta|$.

## Limits

The average need not be a possible result: here results are only $\pm1$.

## Exercises

1. $\langle X\rangle$ for this state?
2. $\Delta Z$ on $|0\rangle$?

### Solutions

1. $\sin\theta$.
2. 0.

## Summary

- Averages are $\langle\psi|A|\psi\rangle$.
