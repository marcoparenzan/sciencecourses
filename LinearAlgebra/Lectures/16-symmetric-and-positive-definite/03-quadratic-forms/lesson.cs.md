# 16.3 Quadratic forms

**Question.** What shape is $z = 2x^2 + 2xy + 2y^2$?

**You need:** 16.2. **You get:** $x^\mathsf{T}Ax$ and its surface.

## The picture

```ndsharp
NewFigure(7, 6);
Space(4, 25, -50);
Surface((x, y) => (2 * x * x + 2 * x * y + 2 * y * y) / 5 - 2, 3);
Title("the bowl, lowered and scaled by 1/5");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x^\mathsf{T}Ax = \sum_{ij} a_{ij}x_ix_j, \qquad A = \begin{bmatrix}2&1\\1&2\end{bmatrix} \tag{1}$$

Only the symmetric part counts. In eigen-coordinates $y = Q^\mathsf{T}x$ the cross terms vanish:

$$x^\mathsf{T}Ax = \sum_k \lambda_k y_k^2 \tag{2}$$

Here $3y_1^2 + y_2^2$: a bowl, steeper along $(1,1)$.

## Compute

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
var (w, Q) = EigSymmetric(A);
double[] p = [0.7, -0.4];
var y = Multiply(Transpose(Q), p);
Console.WriteLine($"x^T A x = {Dot(p, Multiply(A, p)):0.####}");
Console.WriteLine($"sum of lambda y^2 = {w[0] * y[0] * y[0] + w[1] * y[1] * y[1]:0.####}");
```

```text
x^T A x = 0.74
sum of lambda y^2 = 0.74
```

## Check

```ndsharp
Check(Abs(Dot(p, Multiply(A, p)) - (w[0] * y[0] * y[0] + w[1] * y[1] * y[1])) < 1e-9, "same value");
Check(Abs(w[0] - 3) < 1e-9 && Abs(w[1] - 1) < 1e-9, "3 and 1");
Console.WriteLine("a bowl");
```

```text
a bowl
```

### Answer

A bowl with its bottom at the origin, curving 3 along $(1,1)$ and 1 along $(1,-1)$.

## Limits

Forms see only second-degree terms: no tilt, no shift.

## Exercises

1. The symmetric matrix of $x^2 + 4xy$?
2. Shape of $x^2 - y^2$?

### Solutions

1. $\begin{bmatrix}1&2\\2&0\end{bmatrix}$.
2. A saddle.

## Summary

- A quadratic form is a sum of squares along the eigen-axes.
