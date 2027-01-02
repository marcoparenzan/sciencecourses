# 7.9 A = CR: independent columns times row echelon form

**Question.** In $\begin{bmatrix}2&4&-1&1\\1&2&3&4\\1&2&1&2\end{bmatrix}$ only some columns bring something new. How is the whole matrix built from them, and why are there as many independent rows as columns?

**You need:** 7.3, 7.5, 7.8. **You get:** a factorisation that shows the rank.

## The picture

The four columns are arrows in space. They all lie in one plane: two of them are enough.

```ndsharp
double[,] A = Matrix([2, 4, -1, 1], [1, 2, 3, 4], [1, 2, 1, 2]);
NewFigure(7, 6);
Space(4, 20, -50);
string[] colors = [Blue, Gray, Orange, "#1b9e5a"];
foreach (int j in new[] { 1, 0, 2, 3 }) Arrow3(Column(A, j), colors[j], label: $"column {j + 1}");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Go through the columns from left to right and keep each one that is **not** a combination of those already kept. Put the kept columns in $C$ ($m\times r$). Every column of $A$ is a combination of them; write its coefficients as the matching column of $R$ ($r\times n$):

$$A = CR \tag{1}$$

$R$ is the reduced row echelon form of $A$ (7.3) without its zero rows, and the columns of $C$ are the **pivot columns**.

Now read (1) **by rows**: each row of $A$ is a combination of the rows of $R$, with coefficients from $C$. The rows of $R$ are independent, because they contain the identity in the pivot columns; and because the columns of $C$ are independent, each row of $R$ is in turn a combination of the rows of $A$. So the row space has dimension $r$ too:

$$\text{row rank} = \text{column rank} = r \tag{2}$$

## Compute

```ndsharp
var echelon = Rref(A);
int r = echelon.Rank;
var C = new double[3, r];
var R = new double[r, 4];
for (int k = 0; k < r; k++)
{
    for (int i = 0; i < 3; i++) C[i, k] = A[i, echelon.Pivots[k]];
    for (int j = 0; j < 4; j++) R[k, j] = echelon.R[k, j];
}
Console.WriteLine($"pivot columns: {Show(echelon.Pivots.Select(p => p + 1))}, rank {r}");
Console.WriteLine("C =\n" + Show(C));
Console.WriteLine("R =\n" + Show(R));
```

```text
pivot columns: [1 3], rank 2
C =
[ 2  -1 ]
[ 1   3 ]
[ 1   1 ]
R =
[ 1  2  0  1 ]
[ 0  0  1  1 ]
```

## Check

The product gives $A$ back, and the transpose has the same rank.

```ndsharp
var product = new double[3, 4];
for (int i = 0; i < 3; i++) for (int j = 0; j < 4; j++) for (int k = 0; k < r; k++) product[i, j] += C[i, k] * R[k, j];
Check(Enumerable.Range(0, 3).All(i => Enumerable.Range(0, 4).All(j => Math.Abs(product[i, j] - A[i, j]) < 1e-9)), "A = CR");
Check(MatrixRank(A) == r && MatrixRank(Transpose(A)) == r, "row rank = column rank");
Console.WriteLine($"rank of A {MatrixRank(A)}, of its transpose {MatrixRank(Transpose(A))}");
```

```text
rank of A 2, of its transpose 2
```

### Answer

Columns 1 and 3 are enough. Column 2 is twice column 1, and column 4 is column 1 plus column 3: that is exactly what the rows of $R$ say, $(1,2,0,1)$ and $(0,0,1,1)$. Read by rows, the same product shows that $A$ has two independent rows, as many as its independent columns.

## Limits

$C$ is made of real columns of $A$, which keeps their meaning, but the decision "is this column new?" is fragile with rounded data: a pivot of $10^{-12}$ may be noise. The singular value decomposition measures how new each direction is (17.2, 17.5).

## Exercises

1. Write $C$ and $R$ for $\begin{bmatrix}1&2\\3&6\end{bmatrix}$.
2. All the columns of $A$ are independent. What are $C$ and $R$?

### Solutions

1. $C = \begin{bmatrix}1\\3\end{bmatrix}$, $R = \begin{bmatrix}1&2\end{bmatrix}$: the rank one piece of 7.8.
2. $C = A$ and $R = I$.

## Summary

- $A = CR$: the independent columns, times the recipe that rebuilds all of them.
- The same product read by rows gives row rank = column rank.
