# 8.7 Similar matrices: one movement, many tables

**Question.** $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ and $\begin{bmatrix}3&0\\1&1\end{bmatrix}$ look different. Can they be the same movement?

**You need:** 8.5. **You get:** what stays when the basis changes.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
double[,] M = Matrix([3, 0], [1, 1]);
double[,] B = Matrix([2, -1], [1, 1]);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(A, extent: 2); Arrow(Column(A, 0), Blue); Arrow(Column(A, 1), Orange); AxisEqual(); XLim(-7, 7); YLim(-7, 7); Title("first table");
Subplot(1, 2, 2); TransformedGrid(M, extent: 2); Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange); AxisEqual(); XLim(-7, 7); YLim(-7, 7); Title("second table");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$A$ and $M$ are **similar** when $M = B^{-1}AB$ for an invertible $B$: the same map, written in the basis $B$. Similar matrices share

$$\det M = \det A, \qquad \operatorname{tr} M = \operatorname{tr} A \tag{1}$$

where the trace $\operatorname{tr}$ is the sum of the diagonal. They share the rank and the eigenvalues too.

## Compute

```ndsharp
double Trace(double[,] X) => X[0, 0] + X[1, 1];
var similar = Multiply(Inverse(B), Multiply(A, B));
Console.WriteLine(Show(similar, "0.####"));
foreach (var (name, X) in new[] { ("A", A), ("M", M) })
    Console.WriteLine($"{name}: trace {Trace(X):0.##}, det {Det(X):0.##}, eigenvalues {Show(Eigenvalues(X))}");
```

```text
[ 3  0 ]
[ 1  1 ]
A: trace 4, det 3, eigenvalues [3+0j, 1+0j]
M: trace 4, det 3, eigenvalues [3+0j, 1+0j]
```

## Check

```ndsharp
Check(similar.Cast<double>().Zip(M.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "M = B^-1 A B");
Check(Abs(Trace(A) - Trace(M)) < 1e-12 && Abs(Det(A) - Det(M)) < 1e-12, "invariants");
Console.WriteLine("similar");
```

```text
similar
```

### Answer

Yes: with $B$ made of $(2,1)$ and $(-1,1)$ the first becomes the second.

## Limits

Equal trace and determinant do not guarantee similarity: $I$ and the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ have both equal, yet $B^{-1}IB = I$ always.

## Exercises

1. Is $2I$ similar to any other matrix?
2. Show that $\det(B^{-1}AB) = \det A$.

### Solutions

1. No: $B^{-1}(2I)B = 2I$.
2. Determinants multiply (11.6), and $\det B^{-1}\det B = 1$.

## Summary

- Similar matrices are one map in different bases.
- Trace, determinant, rank and eigenvalues belong to the map, not to the table.
