# 11.7 Cramer's rule and the adjugate

**Question.** Solve $2x - y = 1$, $x + y = 5$ using areas only.

**You need:** 11.3, 4.2. **You get:** a formula for the solution.

## The picture

```ndsharp
double[] a1 = [2, 1], a2 = [-1, 1], b = [1, 5];
NewFigure(10, 4.5);
Subplot(1, 2, 1); Polygon([0, a1[0], a1[0] + a2[0], a2[0]], [0, a1[1], a1[1] + a2[1], a2[1]], Blue, 0.4); Arrow(a1, Blue); Arrow(a2, Orange); AxisEqual(); Grid(); XLim(-2, 4); YLim(-1, 6); Title("on a1, a2: area 3");
Subplot(1, 2, 2); Polygon([0, b[0], b[0] + a2[0], a2[0]], [0, b[1], b[1] + a2[1], a2[1]], Orange, 0.4); Arrow(b, Black); Arrow(a2, Orange); AxisEqual(); Grid(); XLim(-2, 4); YLim(-1, 7); Title("on b, a2: area 6");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Since $b = x a_1 + y a_2$, linearity gives $\det[b\;a_2] = x\det[a_1\;a_2]$: the term with $a_2$ twice vanishes. So

$$x = \frac{\det[b\;a_2]}{\det A}, \qquad y = \frac{\det[a_1\;b]}{\det A} \tag{1}$$

The same idea gives $A^{-1} = \operatorname{adj}(A)/\det A$, the adjugate being the transposed matrix of cofactors.

## Compute

```ndsharp
double D(double[] u, double[] v) => u[0] * v[1] - u[1] * v[0];
double x = D(b, a2) / D(a1, a2), y = D(a1, b) / D(a1, a2);
Console.WriteLine($"areas {D(a1, a2)}, {D(b, a2)}, {D(a1, b)}: x = {x}, y = {y}");
```

```text
areas 3, 6, 9: x = 2, y = 3
```

## Check

```ndsharp
var s = Solve(FromColumns(a1, a2), b);
Console.WriteLine("Solve: " + Show(s, "0.####"));
Check(x == 2 && y == 3 && Norm(s.Map(new double[] { 2, 3 }, (p, q) => p - q)) < 1e-12, "(2, 3)");
```

```text
Solve: [2 3]
```

### Answer

$x = 6/3 = 2$, $y = 9/3 = 3$.

## Limits

Cramer's rule is for theory and for 2×2 or 3×3 by hand. For larger systems it is far slower and less accurate than elimination.

## Exercises

1. What does (1) say when $\det A = 0$?
2. Write the adjugate of $\begin{bmatrix}a&b\\c&d\end{bmatrix}$.

### Solutions

1. Nothing: the rule needs $\det A \ne 0$.
2. $\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.

## Summary

- Each unknown is a ratio of areas or volumes.
