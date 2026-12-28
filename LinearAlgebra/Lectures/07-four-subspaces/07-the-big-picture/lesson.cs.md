# 7.7 The big picture: two spaces on each side, at right angles

**Question.** For $A = \begin{bmatrix}1&2\\2&4\end{bmatrix}$ and $x = (3,1)$: which part of $x$ does the work?

**You need:** 7.6, 1.5. **You get:** the whole action of a matrix in one picture.

## The picture

```ndsharp
double[,] A = Matrix([1, 2], [2, 4]);
double[] x = [3, 1], xr = [1, 2], xn = [2, -1];
NewFigure(11, 5);
Subplot(1, 2, 1);
Plot([-3, 3], [-6, 6], Blue, 1, label: "row space"); Plot([-4, 4], [2, -2], Gray, 1, label: "null space");
Arrow(x, Black, label: "x"); Arrow(xr, Blue, label: "x_r"); Arrow(xn, Gray, label: "x_n");
Grid(); AxisEqual(); XLim(-4, 5); YLim(-3, 4); Legend("upper left"); Title("input");
Subplot(1, 2, 2);
Plot([-3, 6], [-6, 12], Orange, 1, label: "column space"); Plot([-6, 6], [3, -3], Gray, 1, label: "left null space");
Arrow(Multiply(A, x), Black, label: "A x = A x_r");
Grid(); AxisEqual(); XLim(-4, 8); YLim(-3, 11); Legend("upper left"); Title("output");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

On each side the two subspaces are **orthogonal and fill the space**:

$$N(A) \perp C(A^\mathsf{T}), \qquad N(A^\mathsf{T}) \perp C(A) \tag{1}$$

because $Ax = 0$ says that $x$ is at right angles to every row. So every $x$ splits as $x_r + x_n$, and

$$Ax = Ax_r \tag{2}$$

Between row space and column space the map is one to one.

## Compute

```ndsharp
var u = new double[] { 1, 2 };
var part = u.Map(v => Dot(x, u) / Dot(u, u) * v);
var rest = x.Map(part, (p, q) => p - q);
Console.WriteLine($"x_r = {Show(part, "0.##")}, x_n = {Show(rest, "0.##")}");
Console.WriteLine($"A x = {Show(Multiply(A, x), "0")}, A x_r = {Show(Multiply(A, part), "0")}");
```

```text
x_r = [1 2], x_n = [2 -1]
A x = [5 10], A x_r = [5 10]
```

## Check

```ndsharp
Check(Dot(part, rest) == 0, "at right angles");
Check(Norm(Multiply(A, rest)) == 0, "x_n is sent to zero");
Check(part.SequenceEqual(xr) && Multiply(A, x).SequenceEqual(new double[] { 5, 10 }), "the numbers of the figure");
```

### Answer

Only $x_r = (1,2)$, the part in the row space. $x_n = (2,-1)$ is lost.

## Limits

Orthogonality is what makes the split unique and natural; with another inner product the picture tilts (9.8).

## Exercises

1. Which solution of $Ax = (5,10)$ is shortest?
2. Can a non-zero vector be in both the row space and the null space?

### Solutions

1. $x_r = (1,2)$: any other adds a perpendicular piece.
2. No: it would be at right angles to itself.

## Summary

- Input: row space ⊥ null space. Output: column space ⊥ left null space.
- $A$ carries the row space onto the column space and kills the rest.
