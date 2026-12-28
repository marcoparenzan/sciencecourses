# 18.3 Hermitian matrices

**Question.** What are the eigenvalues of $\begin{bmatrix}2&-i\\i&2\end{bmatrix}$?

**You need:** 18.2, 16.1. **You get:** complex matrices with real spectrum.

## The picture

The value $\langle v, Hv\rangle$ is real for every $v$. Over states $v = (\cos\frac\theta2, i\sin\frac\theta2)$:

```ndsharp
var I = Complex.ImaginaryOne;
var H = ComplexMatrix([2, -I], [I, 2]);
var th = Linspace(0, 360, 361);
var values = th.Map(d => { Complex[] v = [Cos(Radians(d) / 2), I * Sin(Radians(d) / 2)]; return Inner(v, Multiply(H, v)).Real; });
NewFigure(8, 4);
Plot(th, values, Blue, 2); XLabel("θ, degrees"); YLabel("<v, H v>");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$H$ is **Hermitian** when $H^\dagger = H$. Then $\langle v, Hv\rangle$ is real, the eigenvalues are real, and eigenvectors of different eigenvalues are orthogonal: the proofs of 16.1 with $\dagger$ for $\mathsf T$.

## Compute

```ndsharp
var (w, V) = EigHermitian(H);
Console.WriteLine($"eigenvalues {Show(w, "0.####")}");
Console.WriteLine("eigenvectors =\n" + Show(V, "0.####"));
```

```text
eigenvalues [3 1]
eigenvectors =
[  0.7071    0.7071 ]
[ 0.7071i  -0.7071i ]
```

## Check

```ndsharp
Check(Abs(w[0] - 3) < 1e-9 && Abs(w[1] - 1) < 1e-9, "3 and 1");
Check(Inner(Column(V, 0), Column(V, 1)).Magnitude < 1e-9, "orthogonal");
Check(Abs(values.Max() - 3) < 1e-9 && Abs(values.Min() - 1) < 1e-9, "range of the quotient");
Console.WriteLine("3 and 1");
```

```text
3 and 1
```

### Answer

3 and 1.

## Limits

Symmetric with complex entries is not Hermitian and need not have real eigenvalues.

## Exercises

1. Diagonal of a Hermitian matrix?
2. Is $iH$ Hermitian?

### Solutions

1. Real.
2. No: it is anti-Hermitian.

## Summary

- Hermitian: real eigenvalues, orthonormal eigenvectors. These are the observables of quantum mechanics.
