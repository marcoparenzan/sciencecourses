# 24.2 The Schrödinger equation for two levels

**Question.** A system has two states of the same energy, coupled with strength $\Omega$. It starts in the first: where is it at time $t$?

**You need:** 24.1, 15.6. **You get:** the equation of motion.

## The picture

```ndsharp
var t = Linspace(0, 2 * PI, 300);
NewFigure(8, 4.5);
Plot(t, t.Map(s => Pow(Cos(s), 2)), Blue, 2, label: "in state 0");
Plot(t, t.Map(s => Pow(Sin(s), 2)), Orange, 2, label: "in state 1");
XLabel("Ω t"); YLabel("probability"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$i\hbar\,\frac{d}{dt}|\psi\rangle = H|\psi\rangle \tag{1}$$

$H$ is Hermitian, the energy. With $\hbar = 1$ and $H = \Omega X$: $\psi(t) = (\cos\Omega t, -i\sin\Omega t)$.

## Compute

```ndsharp
var I = Complex.ImaginaryOne;
var H = ComplexMatrix([0, 1], [1, 0]);
double time = 1;
var psi = Multiply(Expm(Scale(-I * time, H)), new Complex[] { 1, 0 });
Console.WriteLine($"psi(1) = {Cx(psi)}");
Console.WriteLine($"probabilities {Show(psi.Map(z => z.Magnitude * z.Magnitude), "0.####")}");
```

```text
psi(1) = [0.5403  -0.8415i]
probabilities [0.2919 0.7081]
```

## Check

```ndsharp
Check((psi[0] - Cos(1)).Magnitude < 1e-12 && (psi[1] + I * Sin(1)).Magnitude < 1e-12, "cos, -i sin");
double h = 1e-5;
var later = Multiply(Expm(Scale(-I * (time + h), H)), new Complex[] { 1, 0 });
var rate = later.Map(psi, (p, q) => I * (p - q) / h);
Check(rate.Map(Multiply(H, psi), (p, q) => (p - q).Magnitude).Max() < 1e-4, "equation (1)");
Console.WriteLine("oscillation between the two states");
```

```text
oscillation between the two states
```

### Answer

In the first with probability $\cos^2\Omega t$, in the second with $\sin^2\Omega t$.

## Limits

$H$ is taken constant; a time-dependent $H$ needs a product of many short steps.

## Exercises

1. When is the transfer complete?
2. Why is the factor $i$ essential?

### Solutions

1. At $t = \pi/2\Omega$.
2. It makes $-iH$ anti-Hermitian, so evolution is unitary.

## Summary

- Schrödinger: $i\hbar\,\dot\psi = H\psi$, a linear system like 15.6.
