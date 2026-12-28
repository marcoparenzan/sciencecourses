# 16.2 The spectral theorem

**Question.** Can $\begin{bmatrix}3&1\\1&3\end{bmatrix}$ be written as a sum of two projections with weights?

**You need:** 16.1, 9.3. **You get:** $A = Q\Lambda Q^\mathsf{T}$.

## The picture

```ndsharp
double[,] A = Matrix([3, 1], [1, 3]);
var (w, Q) = EigSymmetric(A);
double[] x = [2, 0.5];
var p1 = Column(Q, 0).Map(v => Dot(Column(Q, 0), x) * v);
var p2 = Column(Q, 1).Map(v => Dot(Column(Q, 1), x) * v);
NewFigure(6, 6);
Arrow(x, Black, "x"); Arrow(p1, Blue, "part along q1"); Arrow(p2, Orange, "part along q2");
Arrow(Multiply(A, x), Green, "A x = 4 first + 2 second");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Every real symmetric matrix has an orthonormal basis of eigenvectors, even with repeated eigenvalues:

$$A = Q\Lambda Q^\mathsf{T} = \sum_k \lambda_k q_k q_k^\mathsf{T} \tag{1}$$

Each $q_kq_k^\mathsf{T}$ projects onto one axis: split, stretch, add.

## Compute

```ndsharp
var P1 = Outer(Column(Q, 0), Column(Q, 0));
var P2 = Outer(Column(Q, 1), Column(Q, 1));
Console.WriteLine($"eigenvalues {Show(w, "0.##")}");
Console.WriteLine("P1 =\n" + Show(P1) + "\nP2 =\n" + Show(P2));
```

```text
eigenvalues [4 2]
P1 =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
P2 =
[  0.5  -0.5 ]
[ -0.5   0.5 ]
```

## Check

```ndsharp
Check(Subtract(Add(Scale(w[0], P1), Scale(w[1], P2)), A).Cast<double>().All(v => Abs(v) < 1e-9), "A = 4 P1 + 2 P2");
Check(Subtract(Add(P1, P2), Identity(2)).Cast<double>().All(v => Abs(v) < 1e-9), "P1 + P2 = I");
Console.WriteLine("spectral decomposition");
```

```text
spectral decomposition
```

### Answer

$A = 4P_1 + 2P_2$, with $P_1, P_2$ the projections onto $(1,1)$ and $(1,-1)$.

## Limits

With repeated eigenvalues the axes can be chosen freely; the projection onto the whole eigenspace is unique.

## Exercises

1. $A^2$ from (1)?
2. $P_1P_2$?

### Solutions

1. $16P_1 + 4P_2$.
2. 0.

## Summary

- A symmetric matrix is a weighted sum of perpendicular projections.
