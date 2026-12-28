# 3.3 Four readings of the same product

**Question.** Can $\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5&6\\7&8\end{bmatrix}$ be computed in ways that teach something each?

**You need:** 3.2. **You get:** four views of $AB$; later lessons pick the one that makes them easy.

## The picture

The fourth reading splits the product into two flat maps, each squeezing the plane onto a line:

```ndsharp
double[,] A = Matrix([1, 2], [3, 4]);
double[,] B = Matrix([5, 6], [7, 8]);
double[,] Outer(double[] c, double[] r) => Matrix([c[0] * r[0], c[0] * r[1]], [c[1] * r[0], c[1] * r[1]]);
double[,] first = Outer(Column(A, 0), Row(B, 0));
double[,] second = Outer(Column(A, 1), Row(B, 1));

NewFigure(9, 4.5);
Subplot(1, 2, 1); Arrow(Column(first, 1), Orange); Arrow(Column(first, 0), Blue, width: 5); Plot([0, 8], [0, 24], Gray, 0.8, "--"); Grid(); Title("column 1 of A, row 1 of B");
Subplot(1, 2, 2); Arrow(Column(second, 1), Orange); Arrow(Column(second, 0), Blue, width: 5); Plot([0, 18], [0, 36], Gray, 0.8, "--"); Grid(); Title("column 2 of A, row 2 of B");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

In each panel the two columns lie on one line: that is what a matrix of rank one looks like (7.8).

## Equations

With columns $a_k$ of $A$ and rows $\beta_k^\mathsf{T}$ of $B$:

| Reading | Formula |
|---|---|
| entries | $(AB)_{ij} = $ row $i$ of $A$ · column $j$ of $B$ |
| columns | column $j$ of $AB$ = $A\,b_j$ |
| rows | row $i$ of $AB$ = (row $i$ of $A$) $B$ |
| pieces | $AB = \sum_k a_k \beta_k^\mathsf{T}$ |

A column times a row, $a\,\beta^\mathsf{T}$, is a whole matrix: the **outer product**.

## Compute

```ndsharp
var entries = Matrix(
    [Dot(Row(A, 0), Column(B, 0)), Dot(Row(A, 0), Column(B, 1))],
    [Dot(Row(A, 1), Column(B, 0)), Dot(Row(A, 1), Column(B, 1))]);
var columns = FromColumns(Multiply(A, Column(B, 0)), Multiply(A, Column(B, 1)));
var rows = Matrix(Multiply(Transpose(B), Row(A, 0)), Multiply(Transpose(B), Row(A, 1)));
var pieces = Matrix(
    [first[0, 0] + second[0, 0], first[0, 1] + second[0, 1]],
    [first[1, 0] + second[1, 0], first[1, 1] + second[1, 1]]);
Console.WriteLine("first piece:\n" + Show(first) + "\nsecond piece:\n" + Show(second));
Console.WriteLine("sum:\n" + Show(pieces));
```

```text
first piece:
[  5   6 ]
[ 15  18 ]
second piece:
[ 14  16 ]
[ 28  32 ]
sum:
[ 19  22 ]
[ 43  50 ]
```

## Check

```ndsharp
foreach (var M in new[] { entries, columns, rows, pieces })
    Check(M.Cast<double>().SequenceEqual(new double[] { 19, 22, 43, 50 }), "19 22 43 50");
Console.WriteLine("all four readings agree");
```

```text
all four readings agree
```

### Answer

Yes: by entries, by columns, by rows and as a sum of rank-one pieces, always $\begin{bmatrix}19&22\\43&50\end{bmatrix}$.

## Limits

The four readings are the same multiplications in a different order. In floating point a different order can change the last digits.

## Exercises

1. How many rank-one pieces does a product of a $5\times3$ and a $3 \times 4$ have?
2. Write $\begin{bmatrix}1\\2\end{bmatrix}\begin{bmatrix}3&4\end{bmatrix}$.

### Solutions

1. Three.
2. $\begin{bmatrix}3&4\\6&8\end{bmatrix}$.

## Summary

- Entries to compute by hand; columns to see movements.
- Rows to see elimination (5.2).
- Pieces to see the SVD (17.3).
