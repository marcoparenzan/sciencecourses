# 4.1 The row picture: where lines meet

**Question.** Which numbers $x$ and $y$ satisfy both $2x - y = 1$ and $x + y = 5$?

**You need:** the equation of a line, the dot product (1.5). **You get:** the first of the two pictures of a linear system: every equation is a line, and the solution is where the lines meet.

## The picture

```ndsharp
double[] x = Linspace(-1, 5);

NewFigure();
Plot(x, x.Map(t => 2 * t - 1), Blue, 2, label: "2x - y = 1");
Plot(x, x.Map(t => 5 - t), Orange, 2, label: "x + y = 5");
Plot([2], [3], Black, style: "o", markerSize: 9, label: "both");
Grid(); AxisEqual(); XLim(-1, 5); YLim(-1, 7); Legend("upper left");
XLabel("x"); YLabel("y");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

| Symbol | Meaning |
|---|---|
| $(x, y)$ | one point of the plane: a candidate solution |
| one equation | the set of the points that satisfy it: a line |
| $a = (a_1, a_2)$ | the coefficients of one equation: a **row** |

## Equations

$$\begin{aligned} 2x - y &= 1 \\ x + y &= 5 \end{aligned} \tag{1}$$

Each row is a dot product of the coefficients with the unknown point $p = (x, y)$:

$$a \cdot p = b \tag{2}$$

The points that satisfy (2) form a line **at right angles to** $a$: moving from one solution $p$ to another $p'$ gives $a \cdot (p' - p) = 0$.

Adding the two equations removes $y$: $3x = 6$, so $x = 2$, and then $y = 5 - x = 3$.

## Compute

Draw each row of coefficients as an arrow, starting at the solution, over its own line:

```ndsharp
NewFigure();
Plot(x, x.Map(t => 2 * t - 1), Blue, 1.5);
Plot(x, x.Map(t => 5 - t), Orange, 1.5);
Arrow(2, -1, Blue, x0: 2, y0: 3, label: "row 1: (2, -1)");
Arrow(1, 1, Orange, x0: 2, y0: 3, label: "row 2: (1, 1)");
Grid(); AxisEqual(); XLim(-1, 6); YLim(0, 6); Legend("upper left");
ShowFigure();

double[,] A = Matrix([2, -1],
                     [1,  1]);
double[] b = [1, 5];
double[] p = Solve(A, b);
Console.WriteLine("solution: " + Show(p, "0.####"));
```

![Figure 2](lesson.cs_images/cell-004-1.png)

```text
solution: [2 3]
```

Each arrow is at right angles to the line of its own colour.

## Check

Put the solution back into both equations:

```ndsharp
for (int i = 0; i < 2; i++)
    Console.WriteLine($"row {i + 1}: {Dot(Row(A, i), p):0.####} should be {b[i]}");
Check(Norm(Multiply(A, p).Map(b, (l, r) => l - r)) < 1e-12, "A p = b");
```

```text
row 1: 1 should be 1
row 2: 5 should be 5
```

### Answer

$x = 2$ and $y = 3$: the only point on both lines.

## Limits

Two lines need not meet in one point. Parallel lines never meet, and the system has no solution. Two equations of the same line meet everywhere, and there are infinitely many (4.4). Lines that are almost parallel meet, but the meeting point moves a lot when a number changes a little (4.8).

## Exercises

1. Where do $x + 2y = 4$ and $x - y = 1$ meet?
2. Change the second equation of (1) so that there is no solution.
3. Which arrow is at right angles to the line $3x - 4y = 12$?

### Solutions

1. Subtracting, $3y = 3$: $y = 1$, $x = 2$.
2. Any line parallel to the first, such as $2x - y = 4$.
3. $(3, -4)$, the row of its coefficients.

## Summary

- One equation in two unknowns is a line.
- Its coefficients are an arrow at right angles to the line.
- Solving the system is finding the common point.
- The same numbers have a second picture, by columns (4.2).
