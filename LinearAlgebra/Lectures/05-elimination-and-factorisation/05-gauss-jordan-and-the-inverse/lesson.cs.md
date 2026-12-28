# 5.5 Gauss-Jordan and the inverse

**Question.** How do we compute the inverse of $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$?

**You need:** 3.6, 5.3. **You get:** elimination that goes on until the identity appears.

## The picture

The columns of the inverse are the arrows that $A$ sends to the basis arrows:

```ndsharp
double[,] A = Matrix([2, -1, 0], [-1, 2, -1], [0, -1, 2]);
var Ai = Inverse(A);

NewFigure(7, 6);
Space(1.2, 25, -55);
string[] colors = [Blue, Orange, Green];
for (int j = 0; j < 3; j++)
{
    Arrow3(Column(Ai, j), colors[j], label: $"goes to e{j + 1}");
    Arrow3(Column(Identity(3), j), Gray, width: 1);
}
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$AX = I$ is three systems with the same matrix, one for each column. Solve them together: eliminate on $[A \mid I]$ below **and above** the pivots, and divide by them:

$$[\,A \mid I\,] \;\longrightarrow\; [\,I \mid A^{-1}\,] \tag{1}$$

## Compute

```ndsharp
var augmented = FromColumns(Column(A, 0), Column(A, 1), Column(A, 2), [1, 0, 0], [0, 1, 0], [0, 0, 1]);
var e = Rref(augmented);
Console.WriteLine(Show(e.R, "0.##"));
var right = FromColumns(Column(e.R, 3), Column(e.R, 4), Column(e.R, 5));
```

```text
[ 1  0  0  0.75  0.5  0.25 ]
[ 0  1  0   0.5    1   0.5 ]
[ 0  0  1  0.25  0.5  0.75 ]
```

## Check

```ndsharp
Console.WriteLine("4 A^-1 =\n" + Show(FromColumns(Column(right, 0).Map(v => 4 * v), Column(right, 1).Map(v => 4 * v), Column(right, 2).Map(v => 4 * v))));
var product = Multiply(A, right);
Check(product.Cast<double>().Zip(Identity(3).Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "A X = I");
Check(Abs(right[0, 0] - 0.75) < 1e-12 && Abs(right[1, 1] - 1) < 1e-12, "the entries of the answer");
```

```text
4 A^-1 =
[ 3  2  1 ]
[ 2  4  2 ]
[ 1  2  3 ]
```

### Answer

$A^{-1} = \tfrac14\begin{bmatrix}3&2&1\\2&4&2\\1&2&3\end{bmatrix}$.

## Limits

The inverse costs about three times one solve and is usually less accurate. Compute it when the inverse itself is wanted, not to solve.

## Exercises

1. What happens with a singular matrix?
2. Invert $\begin{bmatrix}2&1\\5&3\end{bmatrix}$.

### Solutions

1. The left half never becomes $I$: a row of zeros appears.
2. $\begin{bmatrix}3&-1\\-5&2\end{bmatrix}$.

## Summary

- Gauss-Jordan reduces $[A \mid I]$ to $[I \mid A^{-1}]$.
- Column $j$ of the inverse solves $Ax = e_j$.
