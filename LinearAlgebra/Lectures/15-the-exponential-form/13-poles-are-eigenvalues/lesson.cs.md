# 15.13 Poles are eigenvalues

**Question.** A system has the transfer function $H(s) = \dfrac{s+2}{(s+1)(s+4)}$. Where are its poles inside a matrix?

**You need:** 13.3, 14.6, 15.12. **You get:** poles as eigenvalues, eigenvectors as the modes of the motion.

## The picture

On the left the plane of the complex numbers $s$: a cross for each pole, a circle for the zero. On the right what each pole does in time, and the first state of the system.

```ndsharp
var t = Linspace(0, 4, 201);
NewFigure(10, 4);
Subplot(1, 2, 1);
Plot([-1, -4], [0, 0], Blue, style: "x", markerSize: 12, label: "poles");
Plot([-2], [0], Orange, style: "o", markerSize: 9, label: "zero");
XLim(-5, 1); YLim(-2, 2); Grid(); Legend("upper left"); Title("the s plane");
Subplot(1, 2, 2);
Plot(t, t.Map(a => Exp(-a)), Blue, 2, label: "e^-t");
Plot(t, t.Map(a => Exp(-4 * a)), Orange, 2, label: "e^-4t");
Plot(t, t.Map(a => (4 * Exp(-a) - Exp(-4 * a)) / 3), Black, style: "--", label: "x1(t)");
XLabel("time"); Grid(); Legend("upper right"); Title("the modes");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The further left a pole is, the faster its mode dies.

## Equations

Write the system with a **state** $x$, an input $u$ and an output $y$:

$$\dot x = Ax + Bu, \qquad y = Cx + Du \tag{1}$$

With the Laplace transform and zero initial state, $sX = AX + BU$, so

$$H(s) = C(sI - A)^{-1}B + D \tag{2}$$

The inverse has $\det(sI - A)$ in the denominator: the characteristic polynomial (13.3). So a **pole** is an eigenvalue of $A$. Here

$$A = \begin{bmatrix}0&1\\-4&-5\end{bmatrix}, \quad B = \begin{bmatrix}0\\1\end{bmatrix}, \quad C = \begin{bmatrix}2&1\end{bmatrix}, \quad D = 0$$

With no input the motion is a sum of **modes** (15.6), one for each eigenvector:

$$x(t) = c_1 e^{\lambda_1 t} v_1 + c_2 e^{\lambda_2 t} v_2 \tag{3}$$

The eigenvalue says how fast a mode changes, the eigenvector says in which direction of the state it lives.

## Compute

```ndsharp
double[,] A = Matrix([0, 1], [-4, -5]);
double[] B = [0, 1], C = [2, 1], v1 = [1, -1], v2 = [1, -4], x0 = [1, 0];
var poles = Eig(A).Values.Select(z => z.Real).OrderByDescending(z => z).ToArray();
var H1 = Dot(C, Multiply(Inverse(Matrix([1, -1], [4, 6])), B));
// x0 = c1 v1 + c2 v2
var c = Multiply(Inverse(FromColumns(v1, v2)), x0);
var byModes = v1.Map(v2, (a, b) => c[0] * Exp(-1) * a + c[1] * Exp(-4) * b);
var byExpm = Multiply(Expm(A), x0);
Console.WriteLine($"poles = {Show(poles, "0.####")}");
Console.WriteLine($"H(1)  = {H1:0.####}");
Console.WriteLine($"x(1) from the modes: {Show(byModes, "0.####")}");
Console.WriteLine($"x(1) from e^At:      {Show(byExpm, "0.####")}");
```

```text
poles = [-1 -4]
H(1)  = 0.3
x(1) from the modes: [0.4844 -0.4661]
x(1) from e^At:      [0.4844 -0.4661]
```

## Check

```ndsharp
Check(Abs(H1 - 3.0 / 10) < 1e-12, "H(1) = (1+2)/((1+1)(1+4))");
Check(byModes.Map(byExpm, (a, b) => Abs(a - b)).Max() < 1e-12, "modes and exponential agree");
Console.WriteLine("the poles are the eigenvalues of A");
```

```text
the poles are the eigenvalues of A
```

### Answer

They are the eigenvalues $-1$ and $-4$ of the state matrix $A$.

| Eigenvalue of $A$ | Motion |
|---|---|
| real, negative | dies out |
| real, positive | grows |
| complex, negative real part | damped oscillation |
| purely imaginary | steady oscillation, if it is not repeated in a Jordan block (14.6) |
| complex, positive real part | growing oscillation |

## Limits

Every pole is an eigenvalue, but an eigenvalue can be missing from $H$: a mode that the input does not reach or the output does not see (15.14). A repeated eigenvalue with too few eigenvectors also gives $t e^{\lambda t}$ (14.6).

## Exercises

1. Poles for $A = \begin{bmatrix}0&1\\-1&0\end{bmatrix}$?
2. Which mode of this lesson is left after a long time?

### Solutions

1. $\pm i$: a steady oscillation.
2. The slower one, $e^{-t}$, along $v_1$.

## Summary

- Poles are eigenvalues of $A$; eigenvectors are the shapes of the modes.
