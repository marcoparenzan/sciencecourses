# 5.2 Each step is a matrix

**Question.** Is there one matrix that performs all the elimination of $A = \begin{bmatrix}1&2&1\\3&8&1\\0&4&1\end{bmatrix}$?

**You need:** 3.3, 5.1. **You get:** row operations as multiplications on the left.

## The picture

Each step is a shear (2.5) of the space where the columns live:

```ndsharp
double[,] A = Matrix([1, 2, 1], [3, 8, 1], [0, 4, 1]);
double[,] E21 = Matrix([1, 0, 0], [-3, 1, 0], [0, 0, 1]);

NewFigure(12, 5);
foreach (var (k, M, title) in new[] { (1, A, "columns of A"), (2, Multiply(E21, A), "after the first step") })
{
    Subplot(1, 2, k); Space(6.5, 25, -20);
    Arrow3(Column(M, 0), Blue, width: 4); Arrow3(Column(M, 1), Orange); Arrow3(Column(M, 2), Green);
    Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

After the step the blue column has lost its second component.

## Equations

"Subtract 3 times row 1 from row 2" is the matrix $E_{21}$: the identity with $-3$ in row 2, column 1. Then "subtract 2 times row 2 from row 3" is $E_{32}$:

$$E_{32}E_{21}A = U \tag{1}$$

where $U$ is **upper triangular**. The single matrix is $E = E_{32}E_{21}$.

## Compute

```ndsharp
double[,] E32 = Matrix([1, 0, 0], [0, 1, 0], [0, -2, 1]);
var E = Multiply(E32, E21);
var U = Multiply(E, A);
Console.WriteLine("E =\n" + Show(E));
Console.WriteLine("U =\n" + Show(U));
```

```text
E =
[  1   0  0 ]
[ -3   1  0 ]
[  6  -2  1 ]
U =
[ 1  2   1 ]
[ 0  2  -2 ]
[ 0  0   5 ]
```

## Check

```ndsharp
Check(U.Cast<double>().SequenceEqual(new double[] { 1, 2, 1, 0, 2, -2, 0, 0, 5 }), "U");
Check(E.Cast<double>().SequenceEqual(new double[] { 1, 0, 0, -3, 1, 0, 6, -2, 1 }), "E");
Console.WriteLine("rank before and after: " + MatrixRank(A) + " " + MatrixRank(U));
```

```text
rank before and after: 3 3
```

### Answer

Yes: $E = \begin{bmatrix}1&0&0\\-3&1&0\\6&-2&1\end{bmatrix}$.

## Limits

The 6 in the corner of $E$ is no multiplier of any step: the steps interfere. Their inverses, in the opposite order, do not (5.6).

## Exercises

1. What matrix undoes $E_{21}$?
2. Do row operations act on the left or on the right?

### Solutions

1. The same with $+3$.
2. On the left. Multiplying on the right combines columns.

## Summary

- A row operation is a multiplication on the left.
- All of elimination is one matrix $E$, with $EA = U$.
