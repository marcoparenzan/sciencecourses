# 7.6 Row space and left null space

**Question.** Which combination of the **rows** of $\begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$ gives zero?

**You need:** 7.2, 3.8. **You get:** the third and fourth subspaces.

## The picture

```ndsharp
double[,] A = Matrix([1, 0, 1], [0, 1, 1], [1, 1, 2]);
double[] y = Column(NullSpace(Transpose(A)), 0);
NewFigure(12, 5);
Subplot(1, 2, 1); Space(2.2, 30, -70);
Plane(1, 1, -1, 0, Gray, 0.3);
for (int i = 0; i < 3; i++) Arrow3(Row(A, i), Blue);
Arrow3(Column(NullSpace(A), 0), Black);
Title("input side: rows, and the null space");
Subplot(1, 2, 2); Space(2.2, 30, -70);
Plane(1, 1, -1, 0, Gray, 0.3);
for (int j = 0; j < 3; j++) Arrow3(Column(A, j), Orange);
Arrow3(y, Black);
Title("output side: columns, and the left null space");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

| Subspace | Definition | Lives in | Dimension |
|---|---|---|---|
| column space | $C(A)$ | $\mathbb{R}^m$ | $r$ |
| null space | $N(A)$ | $\mathbb{R}^n$ | $n - r$ |
| row space | $C(A^\mathsf{T})$ | $\mathbb{R}^n$ | $r$ |
| left null space | $N(A^\mathsf{T})$ | $\mathbb{R}^m$ | $m - r$ |

"Left" because $y^\mathsf{T}A = 0$. Each $y$ is a recipe of rows that cancels, and a condition on $b$: $y \cdot b = 0$.

## Compute

```ndsharp
Console.WriteLine("y = " + Show(y, "0.##"));
Console.WriteLine("basis of the row space:\n" + Show(Orth(Transpose(A))));
```

```text
y = [-1 -1 1]
basis of the row space:
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
```

## Check

```ndsharp
Console.WriteLine("y^T A = " + Show(Multiply(Transpose(A), y), "0.##"));
Check(Norm(Multiply(Transpose(A), y)) < 1e-12, "left null");
Check(y.SequenceEqual(new double[] { -1, -1, 1 }), "row3 - row1 - row2");
Console.WriteLine($"y.(1,2,3) = {Dot(y, [1, 2, 3])}, y.(1,2,4) = {Dot(y, [1, 2, 4])}");
```

```text
y^T A = [0 0 0]
y.(1,2,3) = 0, y.(1,2,4) = 1
```

### Answer

Row 3 minus row 1 minus row 2.

## Limits

This matrix is symmetric, so the two sides look alike. For an $m \times n$ matrix they are spaces of different sizes.

## Exercises

1. For a 3×4 matrix of rank 2, give the four dimensions.
2. What does $y\cdot b = 0$ mean for $Ax = b$?

### Solutions

1. $C$: 2, $N$: 2, row space: 2, left null: 1.
2. It is a condition for a solution to exist.

## Summary

- Four subspaces, two on each side.
- The left null space holds the conditions on $b$.
