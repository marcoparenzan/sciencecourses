# 6.8 Spaces whose vectors are matrices

**Question.** Can every square matrix be split into a symmetric part and an antisymmetric one?

**You need:** 3.8, 6.6. **You get:** matrices as points of a space of their own.

## The picture

A symmetric movement stretches along perpendicular axes; an antisymmetric one turns by a right angle and stretches:

```ndsharp
double[,] A = Matrix([1, 2], [4, 3]);
double[,] S = Matrix([1, 3], [3, 3]);
double[,] K = Matrix([0, -1], [1, 0]);
NewFigure(12, 4);
foreach (var (i, M, title) in new[] { (1, A, "A"), (2, S, "symmetric part"), (3, K, "antisymmetric part") })
{
    Subplot(1, 3, i); TransformedGrid(M, extent: 1); Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange);
    AxisEqual(); XLim(-8, 8); YLim(-8, 8); Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A = \underbrace{\tfrac12(A + A^\mathsf{T})}_{S,\;S^\mathsf{T} = S} + \underbrace{\tfrac12(A - A^\mathsf{T})}_{K,\;K^\mathsf{T} = -K} \tag{1}$$

The $n\times n$ matrices form a space of dimension $n^2$. Symmetric ones are a subspace of dimension $n(n+1)/2$, antisymmetric ones of dimension $n(n-1)/2$.

## Compute

```ndsharp
var At = Transpose(A);
var sym = Matrix([(A[0, 0] + At[0, 0]) / 2, (A[0, 1] + At[0, 1]) / 2], [(A[1, 0] + At[1, 0]) / 2, (A[1, 1] + At[1, 1]) / 2]);
var anti = Matrix([(A[0, 0] - At[0, 0]) / 2, (A[0, 1] - At[0, 1]) / 2], [(A[1, 0] - At[1, 0]) / 2, (A[1, 1] - At[1, 1]) / 2]);
Console.WriteLine(Show(sym) + "\n+\n" + Show(anti));
foreach (var n in new[] { 2, 3, 10 })
    Console.WriteLine($"n = {n}: {n * n} = {n * (n + 1) / 2} + {n * (n - 1) / 2}");
```

```text
[ 1  3 ]
[ 3  3 ]
+
[ 0  -1 ]
[ 1   0 ]
n = 2: 4 = 3 + 1
n = 3: 9 = 6 + 3
n = 10: 100 = 55 + 45
```

## Check

```ndsharp
Check(sym.Cast<double>().SequenceEqual(S.Cast<double>()) && anti.Cast<double>().SequenceEqual(K.Cast<double>()), "the two parts");
Check(sym.Cast<double>().Zip(anti.Cast<double>(), (p, q) => p + q).SequenceEqual(A.Cast<double>()), "they add up to A");
Console.WriteLine("split");
```

```text
split
```

### Answer

Yes, in exactly one way, by (1).

## Limits

The product of two symmetric matrices is usually not symmetric: the subspace is closed under sums, not under multiplication.

## Exercises

1. What is on the diagonal of an antisymmetric matrix?
2. Dimension of the diagonal 3×3 matrices?

### Solutions

1. Zeros.
2. 3.

## Summary

- Matrices can be added and scaled: they are vectors.
- Symmetric and antisymmetric matrices are complementary subspaces.
