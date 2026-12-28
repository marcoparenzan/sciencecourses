# 23.6 Observables are Hermitian matrices

**Question.** Which values can the quantity $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ show, and with what probabilities for $|0\rangle$?

**You need:** 18.3, 16.2. **You get:** the third rule.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
var (w, Q) = EigSymmetric(A);
NewFigure(6, 6);
Arrow(1, 0, Black, label: "state |0>");
Arrow(Column(Q, 0), Blue, "eigenvector, value 3"); Arrow(Column(Q, 1), Orange, "eigenvector, value 1");
Circle(); AxisEqual(); XLim(-1.3, 1.5); YLim(-1.3, 1.3); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Rule 3.** A measurable quantity is a Hermitian matrix $A = \sum_k a_k P_k$. A measurement returns one eigenvalue $a_k$, with probability

$$p_k = \langle\psi|P_k|\psi\rangle \tag{1}$$

and leaves the state in that eigenspace. Hermitian is what makes the values real and the outcomes orthogonal.

## Compute

```ndsharp
Complex[] psi = [1, 0];
var (values, V) = EigHermitian(ToComplex(A));
var p = Arange(2).Map(k => Pow(Inner(Column(V, (int)k), psi).Magnitude, 2));
Console.WriteLine($"values {Show(values, "0.##")}, probabilities {Show(p, "0.##")}");
```

```text
values [3 1], probabilities [0.5 0.5]
```

## Check

```ndsharp
Check(Abs(values[0] - 3) < 1e-9 && Abs(values[1] - 1) < 1e-9, "3 and 1");
Check(Abs(p[0] - 0.5) < 1e-9 && Abs(p[0] + p[1] - 1) < 1e-9, "half each");
Console.WriteLine("3 or 1");
```

```text
3 or 1
```

### Answer

3 or 1, each with probability $\tfrac12$.

## Limits

The matrix entries themselves are never measured; only eigenvalues come out.

## Exercises

1. Values of $Z$?
2. Outcome of measuring $I$?

### Solutions

1. $\pm1$.
2. Always 1; nothing is learnt and nothing changes.

## Summary

- Observable: Hermitian. Results: eigenvalues. Aftermath: eigenvector.
