# 20.8 Krylov subspaces

**Question.** How much of a huge matrix can be learnt from $b, Ab, A^2b, \dots$?

**You need:** 13.8, 10.3. **You get:** the idea behind large-scale methods.

## The picture

```ndsharp
int n = 200;
var d = Arange(n).Map(k => k < 197 ? 1 + 4.0 * k / 196 : 8 + (k - 196) * 2);   // a diagonal matrix with three outliers
var A = new double[n, n];
for (int i = 0; i < n; i++) A[i, i] = d[i];
var q = new List<double[]> { Ones(n).Map(v => v / Sqrt(n)) };
var estimates = new List<double[]>();
for (int k = 1; k <= 20; k++)
{
    var v = Multiply(A, q[^1]);
    for (int pass = 0; pass < 2; pass++) foreach (var u in q) { double c = Dot(u, v); v = v.Map(u, (a, b) => a - c * b); }
    var Qk = FromColumns(q.ToArray());
    estimates.Add(EigSymmetric(Multiply(Transpose(Qk), Multiply(A, Qk))).Values);
    q.Add(v.Map(a => a / Norm(v)));
}
NewFigure(8, 4.5);
for (int k = 0; k < 20; k++) Plot(estimates[k].Map(_ => k + 1.0), estimates[k], Blue, style: "o", markerSize: 3);
XLabel("size of the Krylov space"); YLabel("eigenvalue estimates");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\mathcal{K}_k = \mathrm{span}(b, Ab, \dots, A^{k-1}b) \tag{1}$$

With an orthonormal basis $Q_k$, the small matrix $Q_k^\mathsf{T}AQ_k$ approximates $A$; the outer eigenvalues appear first (Lanczos, Arnoldi).

## Compute

```ndsharp
Console.WriteLine($"true largest:      {Show(new[] { d[n - 1], d[n - 2], d[n - 3] }, "0.####")}");
Console.WriteLine($"from 20 vectors:   {Show(estimates[^1][..3], "0.####")}");
```

```text
true largest:      [14 12 10]
from 20 vectors:   [14 12 10]
```

## Check

```ndsharp
Check(estimates[^1][..3].Map(new[] { d[n - 1], d[n - 2], d[n - 3] }, (a, b) => Abs(a - b)).Max() < 1e-6, "three largest");
Console.WriteLine("20 multiplications instead of a 200 x 200 problem");
```

```text
20 multiplications instead of a 200 x 200 problem
```

### Answer

A lot about the extreme eigenvalues and about solutions of systems, with a few dozen multiplications.

## Limits

Eigenvalues inside a dense cluster converge slowly; the basis must be kept orthogonal.

## Exercises

1. Dimension of $\mathcal{K}_k$ if $b$ is an eigenvector?
2. Which method of 20 lives in Krylov spaces?

### Solutions

1. 1.
2. Conjugate gradients.

## Summary

- Repeated multiplication explores the directions that matter.
