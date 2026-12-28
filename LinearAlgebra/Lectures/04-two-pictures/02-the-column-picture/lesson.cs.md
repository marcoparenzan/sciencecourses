# 4.2 The column picture: how much of each arrow

**Question.** We have two arrows, $(2, 1)$ and $(-1, 1)$. How much of each must we take to arrive exactly at $(1, 5)$?

**You need:** linear combinations (1.3), the columns of a matrix (2.1), the row picture (4.1). **You get:** the second picture of a linear system, the one that still works in a thousand dimensions.

## The picture

```ndsharp
double[] a1 = [2, 1], a2 = [-1, 1], b = [1, 5];

NewFigure();
Arrow(a1, Blue, label: "column 1");
Arrow(a2, Orange, label: "column 2");
Arrow(b, Black, label: "b");
Grid(); AxisEqual(); XLim(-4, 6); YLim(-1, 6); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

| Symbol | Meaning |
|---|---|
| $a_1, a_2$ | the columns of $A$: two arrows we may stretch |
| $x, y$ | how much of each: the unknowns |
| $b$ | the target |

## Equations

The two equations of 4.1 are one equation between arrows:

$$x \begin{bmatrix}2\\1\end{bmatrix} + y \begin{bmatrix}-1\\1\end{bmatrix} = \begin{bmatrix}1\\5\end{bmatrix} \tag{1}$$

Read it line by line and you get $2x - y = 1$ and $x + y = 5$ again. In short:

$$x\,a_1 + y\,a_2 = b \quad\Longleftrightarrow\quad A \begin{bmatrix}x\\y\end{bmatrix} = b \tag{2}$$

**Solving $Ax = b$ is finding the combination of the columns that gives $b$.**

## Compute

```ndsharp
double[,] A = FromColumns(a1, a2);
double[] c = Solve(A, b);
Console.WriteLine("A =\n" + Show(A));
Console.WriteLine("weights: " + Show(c, "0.####"));

NewFigure();
TransformedGrid(A, extent: 4, color: "#d0d0d0");
var first = a1.Map(v => c[0] * v);
Arrow(first[0], first[1], Blue, label: "2 × column 1");
Arrow(c[1] * a2[0], c[1] * a2[1], Orange, x0: first[0], y0: first[1], label: "3 × column 2");
Arrow(b, Black, label: "b");
AxisEqual(); XLim(-3, 6); YLim(-1, 7); Legend("upper left");
ShowFigure();
```

```text
A =
[ 2  -1 ]
[ 1   1 ]
weights: [2 3]
```

![Figure 2](lesson.cs_images/cell-004-1.png)

The columns draw a slanted grid. The solution is the address of $b$ on that grid: 2 along blue, 3 along orange. The picture is the one of lesson 2.1, read backwards: there we knew the address and looked for the point.

## Check

Without solving again, add the two stretched arrows:

```ndsharp
double[] sum = a1.Map(a2, (p, q) => 2 * p + 3 * q);
Console.WriteLine("2 a1 + 3 a2 = " + Show(sum, "0.####"));
Check(Norm(sum.Map(b, (p, q) => p - q)) < 1e-12, "the combination reaches b");
```

```text
2 a1 + 3 a2 = [1 5]
```

### Answer

Two of the first arrow and three of the second: the same $x = 2$, $y = 3$ that the lines of 4.1 gave as a meeting point.

## Limits

If the two columns lie on one line, their combinations fill only that line. Then $b$ is reachable only when it is on the line, and in that case in infinitely many ways (4.5). The column space (7.1) is this idea in general.

## Exercises

1. Write $(3, 3)$ as a combination of $(1, 0)$ and $(1, 1)$.
2. For which numbers $t$ can $(t, 6)$ be reached with the columns $(1, 2)$ and $(2, 4)$?
3. What are the weights when $b$ equals the second column?

### Solutions

1. $0\cdot(1,0) + 3\cdot(1,1)$.
2. Both columns are on the line of $(1, 2)$, so only $t = 3$.
3. $x = 0$, $y = 1$.

## Summary

- A system is one equation between arrows.
- The unknowns are the weights of the columns.
- A solution exists when $b$ is a combination of the columns.
