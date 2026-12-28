# 14.7 Schur's triangular form

**Question.** Can every matrix be made triangular by a rotation of the basis?

**You need:** 13.2, 10.2. **You get:** the stable cousin of the Jordan form.

## The picture

```ndsharp
double[,] A = Matrix([5, -1], [4, 1]);
double[] q1 = [1 / Sqrt(5), 2 / Sqrt(5)], q2 = [-2 / Sqrt(5), 1 / Sqrt(5)];
NewFigure(6, 6);
Arrow(q1, Blue, "q1, an eigenvector"); Arrow(q2, Orange, "q2, at right angles");
Arrow(Multiply(A, q2).Map(x => x / 3), Green, "A q2 / 3");
Circle();
AxisEqual(); XLim(-2.5, 2); YLim(-1.5, 2); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For every square $A$ there are a unitary $Q$ (orthogonal if the eigenvalues are real) and an upper triangular $T$ with

$$A = QTQ^\mathsf{T} \tag{1}$$

Proof by induction: take one unit eigenvector as $q_1$, complete it to an orthonormal basis, repeat on the rest. The diagonal of $T$ holds the eigenvalues.

## Compute

```ndsharp
var Q = FromColumns(q1, q2);
var T = Multiply(Multiply(Transpose(Q), A), Q);
Console.WriteLine("T =\n" + Show(T));
```

```text
T =
[ 3  -5 ]
[ 0   3 ]
```

## Check

```ndsharp
Check(Abs(T[1, 0]) < 1e-12 && Abs(T[0, 0] - 3) < 1e-12 && Abs(T[1, 1] - 3) < 1e-12 && Abs(T[0, 1] + 5) < 1e-12, "triangular");
Console.WriteLine("triangular in an orthonormal basis");
```

```text
triangular in an orthonormal basis
```

### Answer

Yes, over the complex numbers. Here $T = \begin{bmatrix}3&-5\\0&3\end{bmatrix}$.

## Limits

$T$ is not unique, and it is not diagonal even when $A$ can be diagonalised by a skew basis.

## Exercises

1. What is $T$ for a symmetric $A$?
2. $\det A$ from $T$?

### Solutions

1. Diagonal (16.2).
2. The product of its diagonal.

## Summary

- An orthonormal basis always reaches triangular form.
