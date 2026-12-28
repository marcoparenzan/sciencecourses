# 5.6 A = LU

**Question.** Elimination turned $A$ into $U$. What turns $U$ back into $A$?

**You need:** 5.2. **You get:** the first great factorisation.

## The picture

```ndsharp
double[,] A = Matrix([1, 2, 1], [3, 8, 1], [0, 4, 1]);
double[,] L = Matrix([1, 0, 0], [3, 1, 0], [0, 2, 1]);
double[,] U = Matrix([1, 2, 1], [0, 2, -2], [0, 0, 5]);

double[][] Cells(double[,] M) => Enumerable.Range(0, 3).Select(i => Row(M, i)).ToArray();
NewFigure(12, 3.8);
foreach (var (k, M, title) in new[] { (1, A, "A"), (2, L, "L: below"), (3, U, "U: above") })
{
    Subplot(1, 3, k);
    Image(Cells(M), 0, 3, 0, 3, topFirst: true, min: -8, max: 8);
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) Text(j + 0.4, 2.45 - i, M[i, j].ToString());
    Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

From $E_{32}E_{21}A = U$, undo the steps in reverse order:

$$A = E_{21}^{-1}E_{32}^{-1}\,U = LU \tag{1}$$

$L$ is lower triangular with ones on the diagonal, and **its entries are exactly the multipliers**: 3 in position (2,1), 2 in position (3,2).

## Compute

```ndsharp
Console.WriteLine("L U =\n" + Show(Multiply(L, U)));
var sum = new double[3, 3];
for (int k = 0; k < 3; k++)
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++) sum[i, j] += L[i, k] * U[k, j];
Console.WriteLine("as a sum of pieces:\n" + Show(sum));
```

```text
L U =
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
as a sum of pieces:
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
```

## Check

```ndsharp
Check(Multiply(L, U).Cast<double>().SequenceEqual(A.Cast<double>()), "L U = A");
Console.WriteLine($"det A = {Det(A):0.##}, product of the pivots = {U[0, 0] * U[1, 1] * U[2, 2]}");
```

```text
det A = 10, product of the pivots = 10
```

### Answer

The lower triangular matrix $L$ of the multipliers: $A = LU$.

## Limits

Without row exchanges not every invertible matrix has an LU factorisation: $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ has none. See 5.7.

## Exercises

1. Factor $\begin{bmatrix}2&1\\6&8\end{bmatrix}$.
2. How can the pivots be taken out of $U$?

### Solutions

1. $L = \begin{bmatrix}1&0\\3&1\end{bmatrix}$, $U = \begin{bmatrix}2&1\\0&5\end{bmatrix}$.
2. $A = LDU'$ with $D$ diagonal and $U'$ with ones.

## Summary

- Elimination is the factorisation $A = LU$.
- $L$ stores the multipliers, $U$ the pivots.
