# 3.6 The inverse: undoing a movement

**Question.** The matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$ has moved the plane. Which matrix puts every point back?

**You need:** 3.5. **You get:** the inverse as the movement run backwards.

## The picture

```ndsharp
double[,] A = Matrix([2, -1], [1, 1]);
double[,] Ai = Inverse(A);

void Panel(int k, double[,] M, string title)
{
    Subplot(1, 3, k);
    TransformedGrid(M, extent: 2);
    Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange);
    AxisEqual(); XLim(-4.5, 4.5); YLim(-4.5, 4.5); Title(title);
}
NewFigure(12, 4);
Panel(1, Identity(2), "start");
Panel(2, A, "after A");
Panel(3, Multiply(Ai, A), "after A, then the inverse");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$A^{-1}$ is the matrix with

$$A^{-1}A = I, \qquad AA^{-1} = I \tag{1}$$

For a $2\times 2$ matrix, when $ad - bc \neq 0$:

$$\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix} \tag{2}$$

To undo two movements, undo the last one first:

$$(AB)^{-1} = B^{-1}A^{-1} \tag{3}$$

## Compute

```ndsharp
Console.WriteLine("A^-1 =\n" + Show(Ai, "0.####"));
Console.WriteLine($"ad - bc = {Det(A)}");
double[,] B = Matrix([1, 1], [0, 1]);
Console.WriteLine("(AB)^-1 =\n" + Show(Inverse(Multiply(A, B)), "0.####"));
Console.WriteLine("B^-1 A^-1 =\n" + Show(Multiply(Inverse(B), Ai), "0.####"));
```

```text
A^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
ad - bc = 3
(AB)^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
B^-1 A^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
```

## Check

```ndsharp
var left = Multiply(Ai, A); var right = Multiply(A, Ai);
Console.WriteLine(Show(left, "0.####"));
Check(left.Cast<double>().Zip(right.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "both sides");
Check(Inverse(Multiply(A, B)).Cast<double>().Zip(Multiply(Inverse(B), Ai).Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "reverse order");
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

$A^{-1} = \tfrac13\begin{bmatrix}1&1\\-1&2\end{bmatrix}$.

## Limits

Only square matrices can have an inverse on both sides, and not all of them do (3.7). To solve a system do not compute the inverse: eliminate (5.3). It is cheaper and more accurate.

## Exercises

1. What is the inverse of a rotation by $\theta$?
2. And of a mirror?

### Solutions

1. The rotation by $-\theta$.
2. The mirror itself.

## Summary

- The inverse runs the movement backwards.
- Undoing a sequence goes in reverse order.
