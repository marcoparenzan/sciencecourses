# 13.3 Trace and determinant

**Question.** A $2\times2$ matrix has trace 6 and determinant 8. What are its eigenvalues?

**You need:** 13.2. **You get:** two quick checks, and a map of all $2\times2$ behaviour.

## The picture

The sign of $(\mathrm{tr})^2 - 4\det$ separates real from complex eigenvalues.

```ndsharp
var tr = Linspace(-7, 7, 141);
NewFigure(7, 5);
Plot(tr, tr.Map(x => x * x / 4), Blue, 2, label: "det = tr²/4");
Plot([6], [8], Black, style: "o", markerSize: 8, label: "the matrix of the question");
Text(-2, 9, "complex pair"); Text(0.5, -3, "real, opposite signs");
XLabel("trace"); YLabel("determinant"); Grid(); Legend("lower left"); YLim(-5, 12);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Comparing coefficients in $\prod(\lambda - \lambda_k)$ with $\det(\lambda I - A)$:

$$\operatorname{tr}A = \sum_k \lambda_k, \qquad \det A = \prod_k \lambda_k \tag{1}$$

For $2\times2$, $\lambda = \tfrac12\left(\mathrm{tr} \pm \sqrt{\mathrm{tr}^2 - 4\det}\right)$.

## Compute

```ndsharp
Console.WriteLine($"from trace and determinant: {Cx(Roots(1, -6, 8))}");
double[,] A = Matrix([3, 1], [1, 3]);
Console.WriteLine($"one such matrix: trace {Trace(A)}, det {Det(A):0.####}, eigenvalues {Cx(Eig(A).Values)}");
```

```text
from trace and determinant: [4  2]
one such matrix: trace 6, det 8, eigenvalues [4  2]
```

## Check

```ndsharp
Seed(2);
var B = Matrix(Randn(4), Randn(4), Randn(4), Randn(4));
var w = Eig(B).Values;
Check((w.Aggregate(Complex.Zero, (s, z) => s + z) - Trace(B)).Magnitude < 1e-9, "sum is the trace");
Check((w.Aggregate(Complex.One, (s, z) => s * z) - Det(B)).Magnitude < 1e-9, "product is the determinant");
Check(Abs(Eig(A).Values[0].Real - 4) < 1e-9 && Abs(Eig(A).Values[1].Real - 2) < 1e-9, "4 and 2");
Console.WriteLine("verified on a random 4x4 as well");
```

```text
verified on a random 4x4 as well
```

### Answer

4 and 2.

## Limits

Trace and determinant do not fix the matrix, nor its eigenvectors. For $n > 2$ they do not even fix the eigenvalues.

## Exercises

1. Eigenvalues with trace 0 and determinant 1?
2. One eigenvalue of a $2\times2$ is 3, the trace is 1: the other?

### Solutions

1. $\pm i$.
2. $-2$.

## Summary

- Trace is the sum, determinant the product of the eigenvalues.
