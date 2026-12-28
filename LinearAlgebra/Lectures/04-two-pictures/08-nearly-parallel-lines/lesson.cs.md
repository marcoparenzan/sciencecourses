# 4.8 Nearly parallel lines: small errors, large changes

**Question.** We change one number of a system by $0.001$. Can the solution jump from $(1, 1)$ to $(0, 2)$?

**You need:** 4.1. **You get:** what an ill-conditioned system is.

## The picture

```ndsharp
double[] t = Linspace(-1, 3);
NewFigure();
Plot(t, t.Map(s => 2 - s), Blue, 1.5, label: "x + y = 2");
Plot(t, t.Map(s => (2.001 - s) / 1.001), Orange, 1.5, label: "x + 1.001 y = 2.001");
Plot(t, t.Map(s => (2.002 - s) / 1.001), Green, 1.5, label: "x + 1.001 y = 2.002");
Plot([1, 0], [1, 2], Black, style: "o");
Grid(); Legend("upper right"); Title("three lines that look like one");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The lines are so close to parallel that the eye cannot separate them, yet they meet far apart.

## Equations

$$\begin{bmatrix}1&1\\1&1.001\end{bmatrix} x = \begin{bmatrix}2\\ b_2\end{bmatrix} \tag{1}$$

Subtracting the rows, $0.001\,y = b_2 - 2$: the error in $b_2$ is divided by $0.001$, that is multiplied by **1000**.

## Compute

```ndsharp
double[,] A = Matrix([1, 1], [1, 1.001]);
var x1 = Solve(A, [2, 2.001]);
var x2 = Solve(A, [2, 2.002]);
Console.WriteLine("b2 = 2.001: " + Show(x1, "0.####"));
Console.WriteLine("b2 = 2.002: " + Show(x2, "0.####"));
double relativeB = 0.001 / Norm([2, 2.001]);
double relativeX = Norm(x2.Map(x1, (a, b) => a - b)) / Norm(x1);
Console.WriteLine($"relative change of b {relativeB:E2}, of x {relativeX:E2}: {relativeX / relativeB:0} times larger");
```

```text
b2 = 2.001: [1 1]
b2 = 2.002: [0 2]
relative change of b 3.53E-004, of x 1.00E+000: 2829 times larger
```

## Check

```ndsharp
Check(Abs(x1[0] - 1) < 1e-9 && Abs(x2[0]) < 1e-9 && Abs(x2[1] - 2) < 1e-9, "the two solutions");
Console.WriteLine($"determinant {Det(A):0.####}");
```

```text
determinant 0.001
```

### Answer

Yes. The change of the solution is about 2800 times larger, in relative terms, than the change of the data.

## Limits

A small determinant alone is not the sign: $0.001\,I$ has a tiny determinant and behaves perfectly. The right measure is the condition number (17.8).

## Exercises

1. What would the factor be with $1.000001$ in place of $1.001$?
2. Are perpendicular lines sensitive?

### Solutions

1. About a thousand times worse.
2. No: errors are not amplified.

## Summary

- Nearly parallel rows, or columns, make the solution sensitive.
- The trouble is in the problem, not in the method of solving.
