# 4.3 Three unknowns: planes in space

**Question.** Where do the three planes $2x - y = 0$, $-x + 2y - z = -1$ and $-3y + 4z = 4$ meet?

**You need:** 1.6, 4.1, 4.2. **You get:** the two pictures with three unknowns.

## The picture

```ndsharp
NewFigure(7, 6);
Space(3, 22, -60);
Planes([[2, -1, 0, 0], [-1, 2, -1, -1], [0, -3, 4, 4]]);
Point3([0, 0, 1], Black, 60);
XLabel("x"); YLabel("y"); ZLabel("z"); Title("the row picture: three planes");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

```ndsharp
double[,] A = Matrix([2, -1, 0], [-1, 2, -1], [0, -3, 4]);
double[] b = [0, -1, 4];

NewFigure(7, 6);
Space(3.2, 20, -30);
Arrow3(Column(A, 0), Blue, label: "column x");
Arrow3(Column(A, 1), Orange, label: "column y");
Arrow3(b, Black, label: "b", width: 6);
Arrow3(Column(A, 2), Green, label: "column z");
Legend("upper left"); Title("the column picture");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-003-1.png)

In the first figure each **equation** is a plane, and two planes cut in a line that pierces the third. In the second each **unknown** owns an arrow, and we look for the weights that build $b$.

## Equations

$$\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-3&4\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix} = \begin{bmatrix}0\\-1\\4\end{bmatrix} \tag{1}$$

$$x\,a_1 + y\,a_2 + z\,a_3 = b \tag{2}$$

Look at $b$: it is the third column (in the figure the green arrow lies on the black one).

## Compute

```ndsharp
double[] x = Solve(A, b);
Console.WriteLine("solution: " + Show(x, "0.####"));
```

```text
solution: [0 0 1]
```

## Check

Each plane contains the point:

```ndsharp
for (int i = 0; i < 3; i++) Console.WriteLine($"plane {i + 1}: {Dot(Row(A, i), x):0.####} = {b[i]}");
Check(Norm(Multiply(A, x).Map(b, (p, q) => p - q)) < 1e-12, "A x = b");
```

```text
plane 1: 0 = 0
plane 2: -1 = -1
plane 3: 4 = 4
```

### Answer

At $(0, 0, 1)$: none of the first two arrows, one of the third.

## Limits

With more than three unknowns there is nothing to draw, but both readings stay: hyperplanes that meet, or $n$ arrows to combine.

## Exercises

1. Which $b$ makes $(1, 1, 1)$ the solution?
2. What do $x = 0$, $y = 0$, $z = 0$ meet in?

### Solutions

1. The sum of the columns, $(1, 0, 1)$.
2. The origin.

## Summary

- Rows: planes and their common point.
- Columns: arrows and the weights that reach $b$.
