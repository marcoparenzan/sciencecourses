# 7.1 The column space: what can be reached

**Question.** For $A = \begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$, which of $(1,2,3)$ and $(1,2,4)$ can be written as $Ax$?

**You need:** 6.3. **You get:** the first of the four subspaces.

## The picture

```ndsharp
double[,] A = Matrix([1, 0, 1], [0, 1, 1], [1, 1, 2]);
NewFigure(7, 6);
Space(3.5, 30, -70);
Plane(1, 1, -1, 0, Gray, 0.35);
Arrow3(Column(A, 0), Blue); Arrow3(Column(A, 1), Orange); Arrow3(Column(A, 2), Green);
Arrow3([1, 2, 3], Black, label: "(1, 2, 3)");
Arrow3([1, 2, 4], "#8e44ad", label: "(1, 2, 4)");
Legend("upper left"); Title("the column space is a plane");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **column space** $C(A)$ is the span of the columns: all the vectors $Ax$. For an $m \times n$ matrix it lives in $\mathbb{R}^m$, and

$$Ax = b \text{ has a solution} \iff b \in C(A) \tag{1}$$

Here the third column is the sum of the first two, so $C(A)$ is the plane $b_3 = b_1 + b_2$.

## Compute

```ndsharp
Console.WriteLine($"rank {MatrixRank(A)}");
Console.WriteLine("an orthonormal basis of C(A):\n" + Show(Orth(A)));
bool Reachable(double[] b) => MatrixRank(FromColumns(Column(A, 0), Column(A, 1), Column(A, 2), b)) == MatrixRank(A);
Console.WriteLine($"(1,2,3): {Reachable([1, 2, 3])}, (1,2,4): {Reachable([1, 2, 4])}");
```

```text
rank 2
an orthonormal basis of C(A):
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
(1,2,3): True, (1,2,4): False
```

## Check

```ndsharp
Console.WriteLine("A (1, 2, 0) = " + Show(Multiply(A, [1.0, 2, 0]), "0"));
Check(Reachable([1, 2, 3]) && !Reachable([1, 2, 4]), "membership");
Check(Multiply(A, [1.0, 2, 0]).SequenceEqual(new double[] { 1, 2, 3 }), "one solution");
```

```text
A (1, 2, 0) = [1 2 3]
```

### Answer

Only $(1,2,3)$, for example as $A(1,2,0)$.

## Limits

Row operations change the column space. Use them to find **which** columns have pivots, then take those columns of the original matrix.

## Exercises

1. What is $C(I)$?
2. What is the column space of the zero matrix?

### Solutions

1. All of $\mathbb{R}^n$.
2. $\{0\}$.

## Summary

- $C(A)$: everything $A$ can produce.
- It decides whether $Ax = b$ is solvable.
