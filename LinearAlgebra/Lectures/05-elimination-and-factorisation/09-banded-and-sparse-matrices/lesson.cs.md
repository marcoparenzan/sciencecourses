# 5.9 Banded and sparse matrices

**Question.** A matrix of size 100000 with three diagonals: can a small computer solve it?

**You need:** 5.6, 5.8. **You get:** what structure saves.

## The picture

```ndsharp
int n = 12;
double[,] A = new double[n, n];
for (int i = 0; i < n; i++) { A[i, i] = 2; if (i > 0) A[i, i - 1] = -1; if (i < n - 1) A[i, i + 1] = -1; }
var U = (double[,])A.Clone();
for (int k = 0; k < n - 1; k++)
{
    double m = U[k + 1, k] / U[k, k];
    for (int j = k; j < n; j++) U[k + 1, j] -= m * U[k, j];
}
double[][] Pattern(double[,] M) => Enumerable.Range(0, n).Select(i => Row(M, i).Map(v => Abs(v) > 1e-12 ? 1.0 : 0.0)).ToArray();
NewFigure(12, 4);
Subplot(1, 3, 1); Image(Pattern(A), 0, n, 0, n, topFirst: true); Title("A");
Subplot(1, 3, 2); Image(Pattern(U), 0, n, 0, n, topFirst: true); Title("U: still a band");
Subplot(1, 3, 3); Image(Pattern(Inverse(A)), 0, n, 0, n, topFirst: true, min: 0, max: 1); Title("the inverse: full");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For a tridiagonal matrix each step touches one row and two numbers: the cost is about $3n$ instead of $n^3/3$, and $3n$ numbers of memory instead of $n^2$.

## Compute

The equations $-x_{i-1} + 2x_i - x_{i+1} = 1$, with zero at both ends, for 100000 unknowns:

```ndsharp
double[] Tridiagonal(int size)
{
    var d = Full(size, 2.0); var r = Ones(size);
    for (int i = 1; i < size; i++) { double m = -1 / d[i - 1]; d[i] -= m * -1; r[i] -= m * r[i - 1]; }
    var x = new double[size];
    x[size - 1] = r[size - 1] / d[size - 1];
    for (int i = size - 2; i >= 0; i--) x[i] = (r[i] + x[i + 1]) / d[i];
    return x;
}
var big = Tridiagonal(100000);
Console.WriteLine($"x[0] = {big[0]:0}, x in the middle = {big[49999]:0}");
```

```text
x[0] = 50000, x in the middle = 1250025000
```

## Check

The exact solution is $x_i = i\,(n+1-i)/2$:

```ndsharp
var small = Tridiagonal(100);
for (int i = 1; i <= 100; i++) Check(Abs(small[i - 1] - i * (101.0 - i) / 2) < 1e-8, "formula");
Console.WriteLine($"x[0] = {small[0]:0.####}, x[49] = {small[49]:0.####}");
```

```text
x[0] = 50, x[49] = 1275
```

### Answer

Yes, at once: a few hundred thousand operations.

## Limits

A general sparse matrix can **fill in** during elimination. Reordering the unknowns reduces it; very large problems use iterations (20.5).

## Exercises

1. Why must one never form the inverse of a sparse matrix?
2. How many non-zeros has the 100000 matrix?

### Solutions

1. It is usually full.
2. $3n - 2 = 299998$.

## Summary

- Banded matrices are solved in linear time.
- The factors stay sparse; the inverse does not.
