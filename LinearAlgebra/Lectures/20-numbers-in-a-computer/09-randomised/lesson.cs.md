# 20.9 Randomised methods

**Question.** Can random vectors find the main directions of a large matrix?

**You need:** 17.5, 6.4. **You get:** the randomised SVD.

## The picture

```ndsharp
Seed(14);
int m = 120, n = 80, r = 5;
var L = Matrix(Arange(m).Map(_ => Randn(r))); var W = Matrix(Arange(r).Map(_ => Randn(n)));
var A = Add(Multiply(L, W), Scale(0.01, Matrix(Arange(m).Map(_ => Randn(n)))));
var exact = Svd(A).S;
var Omega = Matrix(Arange(n).Map(_ => Randn(r + 5)));
var Q = Orth(Multiply(A, Omega));
var approx = Svd(Multiply(Transpose(Q), A)).S;
NewFigure(8, 4.5);
Semilogy(Arange(1, 16), exact[..15], Blue, style: "o-", label: "exact");
Semilogy(Arange(1, approx.Length + 1), approx, Orange, style: "x", markerSize: 10, label: "from 10 random vectors");
XLabel("index"); YLabel("singular value"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$Y = A\Omega$ with random $\Omega$ of $k + p$ columns spans, with high probability, nearly the dominant column space. Then $Q = \mathrm{orth}(Y)$ and

$$A \approx Q\,(Q^\mathsf{T}A) \tag{1}$$

an SVD of a matrix with only $k + p$ rows.

## Compute

```ndsharp
Console.WriteLine($"exact      {Show(exact[..5], "0.###")}");
Console.WriteLine($"randomised {Show(approx[..5], "0.###")}");
```

```text
exact      [107.162 95.854 84.604 83.516 65.178]
randomised [107.161 95.854 84.604 83.515 65.178]
```

## Check

```ndsharp
Check(exact[..5].Map(approx[..5], (a, b) => Abs(a - b) / a).Max() < 1e-3, "the five large values");
Console.WriteLine("good directions from random probes");
```

```text
good directions from random probes
```

### Answer

Yes: a few more probes than the rank capture the large singular values almost exactly.

## Limits

It works when the singular values fall quickly; a flat spectrum gives poor approximations.

## Exercises

1. Why $p$ extra columns?
2. Cost compared with a full SVD?

### Solutions

1. To make missing a direction very unlikely.
2. Proportional to $mn(k+p)$ instead of $mn\min(m,n)$.

## Summary

- Randomness is a cheap way to sample a column space.
