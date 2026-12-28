# 16.6 Cholesky factorisation

**Question.** What is the "square root" $L$ of $\begin{bmatrix}4&2\\2&3\end{bmatrix}$ with $LL^\mathsf{T}$?

**You need:** 16.5, 5.6. **You get:** the fast factorisation for positive definite matrices.

## The picture

$L$ turns round noise into noise with covariance $A$.

```ndsharp
double[,] A = Matrix([4, 2], [2, 3]);
var L = Cholesky(A);
Seed(4);
var round = Enumerable.Range(0, 300).Select(_ => Randn(2)).ToArray();
var shaped = round.Map(p => Multiply(L, p));
NewFigure(10, 5);
Subplot(1, 2, 1); Plot(round.Map(p => p[0]), round.Map(p => p[1]), Gray, style: "o", markerSize: 3); AxisEqual(); XLim(-7, 7); YLim(-7, 7); Title("z");
Subplot(1, 2, 2); Plot(shaped.Map(p => p[0]), shaped.Map(p => p[1]), Blue, style: "o", markerSize: 3); AxisEqual(); XLim(-7, 7); YLim(-7, 7); Title("L z");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A = LL^\mathsf{T}, \qquad L \text{ lower triangular with positive diagonal} \tag{1}$$

It is elimination that uses the symmetry, at half the cost.

## Compute

```ndsharp
Console.WriteLine("L =\n" + Show(L));
```

```text
L =
[ 2       0 ]
[ 1  1.4142 ]
```

## Check

```ndsharp
Check(Abs(L[0, 0] - 2) < 1e-12 && Abs(L[1, 0] - 1) < 1e-12 && Abs(L[1, 1] - Sqrt(2)) < 1e-12, "entries");
Check(Subtract(Multiply(L, Transpose(L)), A).Cast<double>().All(v => Abs(v) < 1e-12), "product");
Console.WriteLine("factored");
```

```text
factored
```

### Answer

$L = \begin{bmatrix}2&0\\1&\sqrt2\end{bmatrix}$.

## Limits

It fails, usefully, when the matrix is not positive definite.

## Exercises

1. $\det A$ from $L$?
2. Cholesky of $\mathrm{diag}(9, 16)$?

### Solutions

1. The square of the product of the diagonal: 8.
2. $\mathrm{diag}(3,4)$.

## Summary

- Positive definite matrices have triangular square roots.
