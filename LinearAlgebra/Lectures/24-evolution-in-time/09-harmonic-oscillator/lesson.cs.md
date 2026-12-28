# 24.9 The harmonic oscillator and ladder operators

**Question.** What are the energy levels of a quantum spring?

**You need:** 24.4, 23.8. **You get:** equally spaced levels from matrix algebra.

## The picture

```ndsharp
int n = 12;
var a = new double[n, n];
for (int k = 1; k < n; k++) a[k - 1, k] = Sqrt(k);
var number = Multiply(Transpose(a), a);
NewFigure(10, 4.5);
Subplot(1, 2, 1); Image(Arange(n).Map(i => Row(a, (int)i)), 0, n, 0, n, topFirst: true); AxisEqual(); Title("lowering operator a");
Subplot(1, 2, 2); foreach (var k in Arange(6)) Plot([0, 1], [k + 0.5, k + 0.5], Blue, 2); XLim(-0.5, 1.5); YLim(0, 6.5); Title("levels E/ħω");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $H = \hbar\omega(a^\dagger a + \tfrac12)$ and $[a, a^\dagger] = 1$:

$$a|n\rangle = \sqrt n\,|n-1\rangle, \qquad a^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle, \qquad E_n = \hbar\omega(n + \tfrac12) \tag{1}$$

## Compute

```ndsharp
var H = Add(number, Scale(0.5, Identity(n)));
var E = EigSymmetric(H).Values;
Console.WriteLine($"lowest levels {Show(Arange(5).Map(k => E[n - 1 - (int)k]), "0.##")}");
var C = Subtract(Multiply(a, Transpose(a)), Multiply(Transpose(a), a));
Console.WriteLine($"diagonal of [a, a+]: {Show(Arange(n).Map(k => C[(int)k, (int)k]), "0.##")}");
```

```text
lowest levels [0.5 1.5 2.5 3.5 4.5]
diagonal of [a, a+]: [1 1 1 1 1 1 1 1 1 1 1 -11]
```

## Check

```ndsharp
for (int k = 0; k < 5; k++) Check(Abs(E[n - 1 - k] - (k + 0.5)) < 1e-9, "n + 1/2");
for (int k = 0; k < n - 1; k++) Check(Abs(C[k, k] - 1) < 1e-9, "[a, a+] = 1 except at the cut");
Console.WriteLine("equally spaced");
```

```text
equally spaced
```

### Answer

$\hbar\omega(n + \tfrac12)$: equally spaced, and never zero.

## Limits

The true matrices are infinite; the cut spoils the last diagonal entry, which is $-11$ here. No finite matrices can obey $[a,a^\dagger]=I$, since the trace of a commutator is zero.

## Exercises

1. $a|0\rangle$?
2. Spacing of the levels?

### Solutions

1. 0.
2. $\hbar\omega$.

## Summary

- Ladder operators climb equal steps.
