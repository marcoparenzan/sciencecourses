# 3.7 When there is no way back

**Question.** Can the movement $\begin{bmatrix}2&1\\4&2\end{bmatrix}$ be undone?

**You need:** 3.6. **You get:** three equivalent signs that a matrix is singular.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [4, 2]);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(Identity(2), extent: 2); Arrow([1.0, 0.0], Blue); Arrow([0.0, 2.0], Orange); AxisEqual(); XLim(-4, 4); YLim(-4, 4); Title("two different arrows");
Subplot(1, 2, 2); TransformedGrid(A, extent: 2); Arrow(Multiply(A, [1, 0]), Blue, width: 5); Arrow(Multiply(A, [0, 2]), Orange); AxisEqual(); Title("one image");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The whole grid is squeezed onto one line, and the blue and orange arrows land on the same place.

## Equations

If $Au = Av$ with $u \neq v$, no matrix can know where to send the point back. Then $w = u - v \neq 0$ with

$$Aw = 0 \tag{1}$$

For a square matrix these say the same thing:

| Sign | Meaning |
|---|---|
| $Aw = 0$ for some $w \neq 0$ | a direction is flattened |
| the columns are dependent | they fill less than the whole space |
| $\det A = 0$ | areas become zero (11.1) |

Such a matrix is **singular**.

## Compute

```ndsharp
Console.WriteLine("A (1, 0) = " + Show(Multiply(A, [1, 0])) + ", A (0, 2) = " + Show(Multiply(A, [0, 2])));
Console.WriteLine("flattened direction:\n" + Show(NullSpace(A)));
Console.WriteLine($"rank {MatrixRank(A)}, determinant {Det(A)}");
try { Inverse(A); Console.WriteLine("inverted"); }
catch (InvalidOperationException e) { Console.WriteLine("Inverse: " + e.Message); }
```

```text
A (1, 0) = [2.0000 4.0000], A (0, 2) = [2.0000 4.0000]
flattened direction:
[ -0.5 ]
[    1 ]
rank 1, determinant 0
Inverse: the matrix is singular
```

## Check

```ndsharp
var w = Column(NullSpace(A), 0);
Check(Norm(Multiply(A, w)) < 1e-12 && Norm(w) > 0, "A w = 0");
Check(Multiply(A, [1, 0]).SequenceEqual(Multiply(A, [0, 2])), "same image");
Console.WriteLine("singular");
```

```text
singular
```

### Answer

No: different points have the same image.

## Limits

On a computer a matrix is rarely exactly singular. $\begin{bmatrix}2&1\\4&2.000001\end{bmatrix}$ has an inverse with huge entries, and it magnifies errors (4.8, 17.8).

## Exercises

1. Is $\begin{bmatrix}1&2\\3&4\end{bmatrix}$ singular?
2. Can a projection other than $I$ be inverted?

### Solutions

1. No: $\det = -2$.
2. No: it sends some direction to zero.

## Summary

- Singular: flattens something, so cannot be undone.
- Signs: a non-zero solution of $Aw = 0$, dependent columns, zero determinant.
