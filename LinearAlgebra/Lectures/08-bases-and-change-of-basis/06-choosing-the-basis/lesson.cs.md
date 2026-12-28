# 8.6 Choosing the basis that makes a map simple

**Question.** What does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ really do to the plane?

**You need:** 8.5. **You get:** the preview of eigenvectors.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
double[] t = Linspace(0, 2 * PI, 200);
var cx = t.Map(Cos); var cy = t.Map(Sin);

NewFigure();
Plot(cx, cy, Gray, 1.5, label: "circle");
Plot(cx.Map(cy, (x, y) => 2 * x + y), cx.Map(cy, (x, y) => x + 2 * y), Black, 1.5, label: "its image");
double h = Sqrt(0.5);
Arrow([h, h], Blue); Arrow([3 * h, 3 * h], Blue, width: 1);
Arrow([h, -h], Orange); Arrow(Multiply(A, [h, -h]), Orange, width: 4);
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The circle becomes an ellipse. Its long axis lies along $(1,1)$, its short one along $(1,-1)$, and arrows in those two directions do not turn.

## Equations

$$A\begin{bmatrix}1\\1\end{bmatrix} = 3\begin{bmatrix}1\\1\end{bmatrix}, \qquad A\begin{bmatrix}1\\-1\end{bmatrix} = 1\begin{bmatrix}1\\-1\end{bmatrix} \tag{1}$$

Take these two arrows as the basis $B$. Then

$$B^{-1}AB = \begin{bmatrix}3&0\\0&1\end{bmatrix} \tag{2}$$

The map is a stretch by 3 along one diagonal, and nothing along the other.

## Compute

```ndsharp
double[,] B = Matrix([1, 1], [1, -1]);
double[,] D = Multiply(Inverse(B), Multiply(A, B));
Console.WriteLine(Show(D, "0.####"));
```

```text
[ 3  0 ]
[ 0  1 ]
```

A basis chosen at random gives no such simplicity:

```ndsharp
double[,] other = Matrix([1, 2], [0, 1]);
Console.WriteLine(Show(Multiply(Inverse(other), Multiply(A, other)), "0.####"));
```

```text
[ 0  -3 ]
[ 1   4 ]
```

## Check

```ndsharp
Check(Abs(D[0, 0] - 3) < 1e-12 && Abs(D[1, 1] - 1) < 1e-12 && Abs(D[0, 1]) < 1e-12 && Abs(D[1, 0]) < 1e-12, "diag(3, 1)");
var found = Eigenvalues(A);
Console.WriteLine("eigenvalues: " + Show(found));
```

```text
eigenvalues: [3+0j, 1+0j]
```

### Answer

It stretches the direction $(1,1)$ three times and leaves $(1,-1)$ alone.

## Limits

Here we guessed the directions. Part 13 finds them for any matrix; some matrices have complex ones (13.5).

## Exercises

1. What does $A$ do to $(2, 0) = (1,1) + (1,-1)$?
2. What is $A^{10}$ in the basis $B$?

### Solutions

1. $3(1,1) + (1,-1) = (4, 2)$.
2. $\operatorname{diag}(3^{10}, 1)$.

## Summary

- Directions that do not turn make the best basis.
- In that basis the map only stretches.
