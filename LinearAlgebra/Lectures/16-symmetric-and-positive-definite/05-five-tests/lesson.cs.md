# 16.5 Positive definite: five tests

**Question.** Is $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$ positive definite?

**You need:** 16.3, 5.3, 11.4. **You get:** equivalent tests.

## The picture

The set $x^\mathsf{T}Ax = 1$ is an ellipsoid when $A$ is positive definite. Its axes:

```ndsharp
double[,] A = Matrix([2, -1, 0], [-1, 2, -1], [0, -1, 2]);
var (w, Q) = EigSymmetric(A);
NewFigure(7, 6);
Space(1.1, 35, -15);
for (int k = 0; k < 3; k++) Arrow3(Column(Q, k).Map(v => v / Sqrt(w[k])), new[] { Blue, Orange, Green }[k], label: $"λ = {w[k]:0.###}");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For symmetric $A$ these are equivalent:

1. $x^\mathsf{T}Ax > 0$ for every $x \ne 0$
2. every eigenvalue is positive
3. every pivot is positive
4. every leading determinant is positive
5. $A = R^\mathsf{T}R$ with independent columns in $R$

## Compute

```ndsharp
var minors = Arange(1, 4).Map(n => Det(Matrix(Arange((int)n).Map(i => Row(A, (int)i)[..(int)n]))));
var pivots = new[] { minors[0], minors[1] / minors[0], minors[2] / minors[1] };
Console.WriteLine($"eigenvalues        {Show(w, "0.####")}");
Console.WriteLine($"leading determinants {Show(minors, "0.####")}");
Console.WriteLine($"pivots             {Show(pivots, "0.####")}");
var L = Cholesky(A);
Console.WriteLine("L with A = L L^T =\n" + Show(L, "0.####"));
```

```text
eigenvalues        [3.4142 2 0.5858]
leading determinants [2 3 4]
pivots             [2 1.5 1.3333]
L with A = L L^T =
[  1.4142        0       0 ]
[ -0.7071   1.2247       0 ]
[       0  -0.8165  1.1547 ]
```

## Check

```ndsharp
Check(w.All(v => v > 0) && minors.All(v => v > 0) && pivots.All(v => v > 0), "all positive");
Check(Subtract(Multiply(L, Transpose(L)), A).Cast<double>().All(v => Abs(v) < 1e-12), "factor");
Seed(3);
for (int k = 0; k < 200; k++) { var x = Randn(3); Check(Dot(x, Multiply(A, x)) > 0, "positive form"); }
Console.WriteLine("positive definite");
```

```text
positive definite
```

### Answer

Yes: eigenvalues $2-\sqrt2$, 2, $2+\sqrt2$ and pivots $2, 3/2, 4/3$ are all positive.

## Limits

Checking many random $x$ proves nothing; the other tests do.

## Exercises

1. Is $I$ positive definite?
2. Positive entries: is that enough?

### Solutions

1. Yes.
2. No: $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ has eigenvalue $-1$.

## Summary

- Positive definite: every direction curves upwards.
