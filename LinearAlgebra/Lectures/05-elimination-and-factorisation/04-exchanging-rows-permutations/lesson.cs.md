# 5.4 Exchanging rows: permutations

**Question.** The system $2y + z = 7$, $x + y = 3$, $2x + z = 5$ starts with a zero where the pivot should be. Is it unsolvable?

**You need:** 5.3. **You get:** permutation matrices.

## The picture

Exchanging two components is a mirror of space:

```ndsharp
double[] v = [3, 1, 0];
NewFigure(7, 6);
Space(3, 25, -60);
Plane(1, -1, 0, 0, Gray, 0.3);
Arrow3(v, Blue, label: "v");
Arrow3([v[1], v[0], v[2]], Orange, label: "first two exchanged");
Legend("upper left"); Title("the mirror x = y");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A **permutation matrix** $P$ is the identity with its rows reordered. $PA$ reorders the rows of $A$ in the same way:

$$P_{12} = \begin{bmatrix}0&1&0\\1&0&0\\0&0&1\end{bmatrix} \tag{1}$$

There are $n!$ permutations of $n$ rows, and $P^{-1} = P^\mathsf{T}$.

## Compute

```ndsharp
double[,] A = Matrix([0, 2, 1], [1, 1, 0], [2, 0, 1]);
double[] b = [7, 3, 5];
double[,] P = Matrix([0, 1, 0], [1, 0, 0], [0, 0, 1]);
Console.WriteLine("P A =\n" + Show(Multiply(P, A)));
Console.WriteLine("P b = " + Show(Multiply(P, b), "0"));
var x = Solve(Multiply(P, A), Multiply(P, b));
Console.WriteLine("x = " + Show(x, "0.####"));
```

```text
P A =
[ 1  1  0 ]
[ 0  2  1 ]
[ 2  0  1 ]
P b = [3 7 5]
x = [1 2 3]
```

## Check

```ndsharp
Console.WriteLine(Show(Multiply(Transpose(P), P)));
Check(Norm(x.Map(new double[] { 1, 2, 3 }, (p, q) => p - q)) < 1e-12, "(1, 2, 3)");
Check(Norm(Multiply(A, x).Map(b, (p, q) => p - q)) < 1e-12, "the original system too");
```

```text
[ 1  0  0 ]
[ 0  1  0 ]
[ 0  0  1 ]
```

### Answer

No: put another equation first. The solution is $(1, 2, 3)$.

## Limits

If the whole column below is zero too, no exchange helps: the matrix is singular. Computers exchange rows even when the pivot is not zero, to take the largest one (20.3).

## Exercises

1. What does $AP$ do?
2. How many permutation matrices are 3×3?

### Solutions

1. It reorders the columns.
2. Six.

## Summary

- A zero pivot is cured by exchanging rows.
- Exchanges are permutation matrices, orthogonal ones.
