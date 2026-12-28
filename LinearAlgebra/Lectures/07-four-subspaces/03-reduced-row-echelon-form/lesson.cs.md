# 7.3 Reduced row echelon form

**Question.** What is left of $\begin{bmatrix}1&2&2&2\\2&4&6&8\\3&6&8&10\end{bmatrix}$ when elimination goes as far as it can?

**You need:** 5.5. **You get:** pivots, free columns, and the null space read off.

## The picture

```ndsharp
double[,] A = Matrix([1, 2, 2, 2], [2, 4, 6, 8], [3, 6, 8, 10]);
var e = Rref(A);
double[][] Cells(double[,] M) => Enumerable.Range(0, 3).Select(i => Row(M, i)).ToArray();
NewFigure(10, 3.6);
foreach (var (k, M, title) in new[] { (1, A, "A"), (2, e.R, "R = rref(A)") })
{
    Subplot(1, 2, k); Image(Cells(M), 0, 4, 0, 3, topFirst: true, min: -10, max: 10);
    for (int i = 0; i < 3; i++) for (int j = 0; j < 4; j++) Text(j + 0.4, 2.45 - i, M[i, j].ToString("0.#"));
    Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

In the **reduced row echelon form** every pivot is 1, is the only non-zero of its column, and each pivot is to the right of the one above.

$$R = \begin{bmatrix}1&2&0&-2\\0&0&1&2\\0&0&0&0\end{bmatrix} \tag{1}$$

Columns 1 and 3 have **pivots**; columns 2 and 4 are **free**. A free column is a combination of the pivot columns before it, with the weights written in $R$.

## Compute

```ndsharp
Console.WriteLine(Show(e.R));
Console.WriteLine("pivot columns (from 0): " + Show(e.Pivots));
Console.WriteLine("null space:\n" + Show(NullSpace(A)));
```

```text
[ 1  2  0  -2 ]
[ 0  0  1   2 ]
[ 0  0  0   0 ]
pivot columns (from 0): [0 2]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

The relations read in $R$ hold for the columns of $A$:

```ndsharp
var c2 = Column(A, 0).Map(v => 2 * v);
var c4 = Column(A, 0).Map(Column(A, 2), (p, q) => -2 * p + 2 * q);
Console.WriteLine($"2 col1 = {Show(c2, "0")}, -2 col1 + 2 col3 = {Show(c4, "0")}");
Check(c2.SequenceEqual(Column(A, 1)) && c4.SequenceEqual(Column(A, 3)), "free columns");
Check(e.Pivots.SequenceEqual(new[] { 0, 2 }), "pivots 1 and 3");
```

```text
2 col1 = [2 4 6], -2 col1 + 2 col3 = [2 8 10]
```

### Answer

The matrix (1), with two pivots: the rank is 2.

## Limits

$R$ is unique, but in floating point the decision "this is zero" uses a tolerance, and the form is fragile. For numerical rank use singular values (17.8).

## Exercises

1. What is the rref of an invertible matrix?
2. How many special solutions has a 3×4 matrix of rank 2?

### Solutions

1. $I$.
2. Two, one for each free column.

## Summary

- rref shows pivots, free variables and dependencies at a glance.
- Row operations keep the relations among columns.
