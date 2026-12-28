# 17.7 The pseudoinverse

**Question.** What is the best "inverse" of $\begin{bmatrix}1&2\\2&4\end{bmatrix}$, and what is $x^+$ for $b = (5, 5)$?

**You need:** 17.4, 10.6, 7.7. **You get:** one formula for every system.

## The picture

```ndsharp
double[,] A = Matrix([1, 2], [2, 4]);
double[] b = [5, 5];
var (U, S, Vt) = Svd(A);
var Ap = Scale(1 / S[0], Outer(Row(Vt, 0), Column(U, 0)));
var x = Multiply(Ap, b);
NewFigure(6, 6);
Plot([-1, 4], [2, -0.5], Gray, label: "all least squares solutions");
Plot([-1, 2], [-2, 4], Blue, style: "--", label: "row space");
Arrow(x, Black, "x+, the shortest");
AxisEqual(); XLim(-1, 4); YLim(-1, 3); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Invert what can be inverted:

$$A^+ = V\Sigma^+U^\mathsf{T}, \qquad \Sigma^+ = \mathrm{diag}(1/\sigma_1, \dots, 1/\sigma_r, 0, \dots) \tag{1}$$

$x^+ = A^+b$ is the **shortest** of all vectors that minimise $|Ax - b|$.

## Compute

```ndsharp
Console.WriteLine("A+ =\n" + Show(Ap));
Console.WriteLine($"x+ = {Show(x, "0.##")}, A x+ = {Show(Multiply(A, x), "0.##")}");
```

```text
A+ =
[ 0.04  0.08 ]
[ 0.08  0.16 ]
x+ = [0.6 1.2], A x+ = [3 6]
```

## Check

```ndsharp
Check(Subtract(Ap, Scale(0.04, A)).Cast<double>().All(v => Abs(v) < 1e-9), "A/25");
var residual = Multiply(A, x).Map(b, (p, q) => p - q);
Check(Norm(Multiply(Transpose(A), residual)) < 1e-9, "least squares");
Check(Abs(Dot(x, [2, -1])) < 1e-9, "in the row space: shortest");
Console.WriteLine("shortest least squares solution");
```

```text
shortest least squares solution
```

### Answer

$A^+ = A/25$ and $x^+ = (0.6, 1.2)$.

## Limits

$A^+$ jumps when a singular value passes through zero: in practice small ones are treated as zero on purpose.

## Exercises

1. $A^+$ for invertible $A$?
2. $AA^+$ is which projection?

### Solutions

1. $A^{-1}$.
2. Onto the column space.

## Summary

- The pseudoinverse solves what can be solved, as briefly as possible.
