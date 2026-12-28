# 13.2 The characteristic polynomial

**Question.** What are the eigenvalues of $\begin{bmatrix}4&1\\2&3\end{bmatrix}$?

**You need:** 13.1, 11.2, 12.7. **You get:** eigenvalues as roots.

## The picture

```ndsharp
double[,] A = Matrix([4, 1], [2, 3]);
var t = Linspace(0, 7, 141);
NewFigure(7, 4.5);
Plot(t, t.Map(l => Det(Subtract(A, Scale(l, Identity(2))))), Blue, 2, label: "det(A - λI)");
Plot([0, 7], [0, 0], Gray);
Plot([2, 5], [0, 0], Black, style: "o", label: "roots");
XLabel("λ"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$p(\lambda) = \det(\lambda I - A)$ is a polynomial of degree $n$: its roots are the eigenvalues. For $2\times 2$

$$p(\lambda) = \lambda^2 - (a + d)\lambda + (ad - bc) \tag{1}$$

Here $\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$.

## Compute

```ndsharp
var p = CharPoly(A);
Console.WriteLine($"coefficients {Show(p, "0.####")}");
Console.WriteLine($"roots {Cx(Roots(p))}");
foreach (var l in new[] { 5.0, 2.0 })
    Console.WriteLine($"lambda = {l}: null space of A - λI\n" + Show(NullSpace(Subtract(A, Scale(l, Identity(2))))));
```

```text
coefficients [1 -7 10]
roots [5  2]
lambda = 5: null space of A - λI
[ 1 ]
[ 1 ]
lambda = 2: null space of A - λI
[ -0.5 ]
[    1 ]
```

## Check

```ndsharp
Check(Abs(p[1] + 7) < 1e-12 && Abs(p[2] - 10) < 1e-12, "coefficients");
Check(Multiply(A, new double[] { 1, 1 }).SequenceEqual(new double[] { 5, 5 }), "(1,1) with 5");
Check(Multiply(A, new double[] { -1, 2 }).SequenceEqual(new double[] { -2, 4 }), "(-1,2) with 2");
Console.WriteLine("5 and 2");
```

```text
5 and 2
```

### Answer

5 with eigenvector $(1,1)$, and 2 with eigenvector $(-1,2)$.

## Limits

For large matrices nobody expands the polynomial: its roots are too sensitive. Eigenvalues are computed by iterations on the matrix (20.7).

## Exercises

1. Eigenvalues of a triangular matrix?
2. When is 0 an eigenvalue?

### Solutions

1. The diagonal entries.
2. When $\det A = 0$.

## Summary

- Solve $\det(A - \lambda I) = 0$, then find each null space.
