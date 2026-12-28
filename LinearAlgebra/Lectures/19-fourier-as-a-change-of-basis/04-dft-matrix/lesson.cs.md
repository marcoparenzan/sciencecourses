# 19.4 The discrete Fourier transform matrix

**Question.** Which frequencies are in a signal of 16 samples?

**You need:** 19.3, 8.4. **You get:** the transform as a change of basis.

## The picture

```ndsharp
int n = 16;
var t = Arange(n);
var x = t.Map(k => Cos(2 * PI * 2 * k / n) + 0.5 * Sin(2 * PI * 5 * k / n));
var F = DftMatrix(n);
var X = Multiply(F, ToComplex(x));
NewFigure(9, 5.5);
Subplot(2, 1, 1); Stem(t, x, Blue); Title("samples: standard basis");
Subplot(2, 1, 2); Stem(t, Abs(X), Orange); Title("|coordinates| in the Fourier basis");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$X = Fx, \qquad F_{jk} = e^{-2\pi ijk/n}, \qquad F^\dagger F = nI \tag{1}$$

so $x = \frac1n F^\dagger X$. Up to $\sqrt n$, $F$ is unitary: the energy is kept,

$$\sum|x_k|^2 = \frac1n\sum|X_j|^2 \tag{2}$$

## Compute

```ndsharp
foreach (var j in Find(n, j => X[j].Magnitude > 1e-9)) Console.WriteLine($"frequency {j}: {Cx(X[j], "0.##")}");
```

```text
frequency 2: 8
frequency 5: -4i
frequency 11: 4i
frequency 14: 8
```

## Check

```ndsharp
Check(Find(n, j => X[j].Magnitude > 1e-9).SequenceEqual(new[] { 2, 5, 11, 14 }), "frequencies");
Check(Norm(X.Map(Spectrum(x), (a, b) => (a - b).Magnitude)) < 1e-9, "same as the library transform");
Check(Abs(x.Sum(v => v * v) - Norm(X) * Norm(X) / n) < 1e-9, "energy");
Console.WriteLine("2 and 5, with their mirrors");
```

```text
2 and 5, with their mirrors
```

### Answer

Frequencies 2 and 5 (and their mirrors 14 and 11).

## Limits

A frequency that does not fit a whole number of periods leaks into all coefficients.

## Exercises

1. $X_0$ is what?
2. For a real signal, $X_{n-j}$?

### Solutions

1. The sum of the samples.
2. $\overline{X_j}$.

## Summary

- The DFT is one matrix: coordinates in the basis of waves.
