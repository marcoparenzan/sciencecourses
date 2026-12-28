# 7.8 Rank one: the building block

**Question.** $\begin{bmatrix}2&1&3\\4&2&6\end{bmatrix}$ has six entries. How many numbers does it really need?

**You need:** 3.3, 7.5. **You get:** matrices made of one column and one row.

## The picture

```ndsharp
double[,] A = Matrix([2, 1, 3], [4, 2, 6]);
NewFigure(7, 6);
Space(4, 20, -50);
double[] row = [2, 1, 3];
Plot3([-1.3 * row[0], 1.3 * row[0]], [-1.3 * row[1], 1.3 * row[1]], [-1.3 * row[2], 1.3 * row[2]], Gray, 1, label: "row space: a line");
Arrow3(Row(A, 0), Blue, label: "row 1"); Arrow3(Row(A, 1).Map(v => v * 0.999), Orange, label: "row 2", width: 1);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A matrix of rank 1 is an outer product:

$$A = u v^\mathsf{T}, \qquad A x = u\,(v \cdot x) \tag{1}$$

It reads how much of $v$ is in $x$ and returns that much of $u$. It needs $m + n$ numbers instead of $mn$. A matrix of rank $r$ is a sum of $r$ such pieces.

## Compute

```ndsharp
double[] u = [1, 2], v = [2, 1, 3];
var product = new double[2, 3];
for (int i = 0; i < 2; i++) for (int j = 0; j < 3; j++) product[i, j] = u[i] * v[j];
Console.WriteLine(Show(product));
double[] x = [1, 1, 1];
Console.WriteLine($"A x = {Show(Multiply(A, x), "0")}, u (v.x) = {Show(u.Map(c => c * Dot(v, x)), "0")}");
Console.WriteLine("flattened directions:\n" + Show(NullSpace(A)));
```

```text
[ 2  1  3 ]
[ 4  2  6 ]
A x = [6 12], u (v.x) = [6 12]
flattened directions:
[ -0.5  -1.5 ]
[    1     0 ]
[    0     1 ]
```

## Check

```ndsharp
Check(product.Cast<double>().SequenceEqual(A.Cast<double>()), "A = u v^T");
Check(MatrixRank(A) == 1 && NullSpace(A).GetLength(1) == 2, "rank 1, null space a plane");
Check(Multiply(A, x).SequenceEqual(u.Map(c => c * Dot(v, x))), "formula (1)");
```

### Answer

Four are enough: $u = (1,2)$ and $v = (2,1,3)$ have five numbers, one of which is a free scale.

## Limits

The pieces of a given matrix are not unique. The singular value decomposition picks the best ones (17.5).

## Exercises

1. What is $(uv^\mathsf{T})^2$?
2. How many numbers for a 1000×1000 matrix of rank 10 stored as pieces?

### Solutions

1. $(v\cdot u)\,uv^\mathsf{T}$.
2. 20000 instead of a million.

## Summary

- Rank one: one column times one row.
- Every matrix is a sum of as many of these as its rank.
