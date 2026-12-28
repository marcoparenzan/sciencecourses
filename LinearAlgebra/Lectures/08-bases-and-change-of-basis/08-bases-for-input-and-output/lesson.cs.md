# 8.8 Different bases for input and output

**Question.** The map $\begin{bmatrix}1&0&1\\0&1&1\end{bmatrix}$ takes space to the plane. Is there a choice of bases that makes its matrix as simple as possible?

**You need:** 2.7, 7.2, 8.5. **You get:** the freedom of two bases.

## The picture

```ndsharp
double[,] A = Matrix([1, 0, 1], [0, 1, 1]);
double[] n = Column(NullSpace(A), 0);

NewFigure(7, 6);
Space(2, 22, -55);
Arrow3([1, 0, 0], Blue, label: "v1");
Arrow3([0, 1, 0], Orange, label: "v2");
Arrow3(n, Green, label: "v3, sent to zero");
Legend("upper left"); Title("an input basis fitted to the map");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With the input basis $V$ and the output basis $W$, the matrix of the map is

$$M = W^{-1}AV \tag{1}$$

Choose $v_3$ in the null space, so its column is zero; choose $w_1 = Av_1$, $w_2 = Av_2$, so the first two columns are $(1,0)$ and $(0,1)$:

$$M = \begin{bmatrix}1&0&0\\0&1&0\end{bmatrix} \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("null direction: " + Show(n, "0.##"));
double[,] V = FromColumns([1, 0, 0], [0, 1, 0], n);
double[,] W = FromColumns(Multiply(A, [1, 0, 0]), Multiply(A, [0, 1, 0]));
double[,] M = Multiply(Inverse(W), Multiply(A, V));
Console.WriteLine(Show(M, "0.####"));
```

```text
null direction: [-1 -1 1]
[ 1  0  0 ]
[ 0  1  0 ]
```

## Check

```ndsharp
Check(Det(V) != 0, "V is a basis");
Check(M.Cast<double>().SequenceEqual(new double[] { 1, 0, 0, 0, 1, 0 }), "identity and zeros");
Console.WriteLine($"rank of A: {MatrixRank(A)} = number of ones");
```

```text
rank of A: 2 = number of ones
```

### Answer

Yes: a 2×2 identity and a column of zeros. In general $I_r$ and zeros, with $r$ the rank.

## Limits

With free choice of both bases only the rank survives. Asking for **orthonormal** bases keeps more information: the singular values (17.3).

## Exercises

1. What is the simplest form of an invertible 3×3 matrix?
2. And of a projection of rank 1 in the plane, with two different bases?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Two spaces, two bases: $W^{-1}AV$.
- Fitted bases reduce any matrix to its rank.
