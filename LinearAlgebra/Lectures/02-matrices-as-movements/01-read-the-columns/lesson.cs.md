# 2.1 Read the columns: where the basis arrows land

**Question.** A movement of the plane sends the arrow one step to the right to $(2, 1)$, and the arrow one step up to $(-1, 1)$. Where does it send the point $(2, 3)$?

**You need:** adding arrows and scaling them (1.2), linear combinations (1.3). **You get:** how to read a matrix as a picture: each column is the place where a basis arrow lands.

## The picture

```ndsharp
double[,] A = Matrix([2, -1],
                     [1,  1]);
double[] e1 = [1, 0], e2 = [0, 1];

NewFigure(9, 4.2);
Subplot(1, 2, 1);
TransformedGrid(Identity(2));
Arrow(e1, Blue); Arrow(e2, Orange);
AxisEqual(); XLim(-4, 5); YLim(-4, 5); Title("before");

Subplot(1, 2, 2);
TransformedGrid(A);
Arrow(Multiply(A, e1), Blue); Arrow(Multiply(A, e2), Orange);
AxisEqual(); XLim(-4, 5); YLim(-4, 5); Title("after");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Blue is the step to the right, orange the step up. After the movement the squares of the grid have become parallelograms, all equal to the one spanned by the blue and orange arrows.

| Symbol | Meaning |
|---|---|
| $e_1, e_2$ | the basis arrows $(1,0)$ and $(0,1)$ |
| $A$ | the matrix of the movement |
| $Av$ | the arrow where $v$ lands |

## Equations

Every arrow is a number of steps to the right and a number of steps up:

$$v = x\,e_1 + y\,e_2 \tag{1}$$

The movement is **linear**: it keeps sums and multiples. So the recipe (1) survives it, with the basis arrows replaced by their images:

$$Av = x\,(Ae_1) + y\,(Ae_2) \tag{2}$$

Two arrows, $Ae_1$ and $Ae_2$, therefore tell everything. Written side by side they are the matrix:

$$A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad Ae_1 = \begin{bmatrix}2\\1\end{bmatrix}, \quad Ae_2 = \begin{bmatrix}-1\\1\end{bmatrix} \tag{3}$$

**The first column is where $e_1$ lands, the second where $e_2$ lands.**

## Compute

Walk 2 steps along the blue image and then 3 along the orange one:

```ndsharp
double[] a1 = Column(A, 0), a2 = Column(A, 1);
double[] along = a1.Map(c => 2 * c), up = a2.Map(c => 3 * c);

NewFigure();
TransformedGrid(A, extent: 4, color: "#d0d0d0");
Arrow(along[0], along[1], Blue, label: "2 A e1");
Arrow(up[0], up[1], Orange, x0: along[0], y0: along[1], label: "3 A e2");
Arrow(Multiply(A, [2, 3]), Black, label: "A (2, 3)");
AxisEqual(); XLim(-3, 6); YLim(-1, 7); Legend("upper left");
ShowFigure();

Console.WriteLine("A =\n" + Show(A));
Console.WriteLine("A (2, 3) = " + Show(Multiply(A, [2, 3]), "0.##"));
```

![Figure 2](lesson.cs_images/cell-004-1.png)

```text
A =
[ 2  -1 ]
[ 1   1 ]
A (2, 3) = [1 5]
```

The black arrow ends on a crossing of the moved grid: 2 lines along blue, 3 along orange. The address of the point did not change, the grid did.

## Check

The rule for a matrix times a vector, rows by columns, gives the same numbers:

```ndsharp
Console.WriteLine($"first:  {A[0, 0] * 2 + A[0, 1] * 3}");
Console.WriteLine($"second: {A[1, 0] * 2 + A[1, 1] * 3}");
Check(Multiply(A, [2.0, 3.0]).SequenceEqual(new[] { 1.0, 5.0 }), "A (2, 3) = (1, 5)");
```

```text
first:  1
second: 5
```

### Answer

The point $(2, 3)$ goes to $(1, 5)$: two of the first column plus three of the second.

## Limits

This reading works for **linear** movements only: the origin stays where it is and grid lines stay straight and evenly spaced. A translation moves the origin, so no 2×2 matrix does it (2.9).

## Exercises

1. Write the matrix that sends $e_1$ to $(0, 1)$ and $e_2$ to $(-1, 0)$. What movement is it?
2. A movement sends $e_1$ to $(1, 0)$ and $e_2$ to $(1, 1)$. Where does $(0, 2)$ go?
3. A matrix has two equal columns. What happens to the grid?

### Solutions

1. $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$: a turn of 90 degrees, counterclockwise.
2. $0\cdot(1,0) + 2\cdot(1,1) = (2, 2)$.
3. Both basis arrows land on the same arrow, so the whole plane is flattened onto one line (or onto the origin, if the column is zero).

## Summary

- A matrix is a movement of space.
- Its columns are the images of the basis arrows.
- $Av$ is the combination of the columns with the numbers in $v$ as weights.
