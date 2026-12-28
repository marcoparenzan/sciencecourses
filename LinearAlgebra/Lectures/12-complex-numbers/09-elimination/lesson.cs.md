# 12.9 Elimination with complex numbers

**Question.** Solve $x + iy = 2$, $ix + y = 0$.

**You need:** 5.1, 12.4. **You get:** the same methods over complex numbers.

## The picture

The unknowns are two points of the plane; the matrix (1) is a turn mixed into each equation.

```ndsharp
var I = Complex.ImaginaryOne;
Complex[,] A = ComplexMatrix([1, I], [I, 1]);
Complex[] b = [2, 0];
var x = Solve(A, b);
NewFigure(6, 6);
Arrow(x[0], Blue, "x"); Arrow(x[1], Orange, "y"); Arrow(I * x[1], Green, "i y");
AxisEqual(); XLim(-1.5, 2.5); YLim(-2, 2); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\begin{bmatrix}1&i\\i&1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}2\\0\end{bmatrix} \tag{1}$$

Subtract $i$ times row 1 from row 2: the second pivot is $1 - i\cdot i = 2$ and the right side $-2i$. So $y = -i$ and $x = 2 - iy = 1$.

## Compute

```ndsharp
Console.WriteLine($"x, y = {Cx(x)}");
var real = Matrix([1, 0, 0, -1], [0, 1, 1, 0], [0, -1, 1, 0], [1, 0, 0, 1]);
Console.WriteLine($"as four real unknowns: {Show(Solve(real, [2, 0, 0, 0]), "0.####")}");
```

```text
x, y = [1  -i]
as four real unknowns: [1 0 0 -1]
```

## Check

```ndsharp
var residual = Multiply(A, x).Map(b, (p, q) => p - q);
Check(Norm(residual) < 1e-12, "A x = b");
Check((x[0] - 1).Magnitude < 1e-12 && (x[1] + I).Magnitude < 1e-12, "x = 1, y = -i");
Console.WriteLine("solved");
```

```text
solved
```

### Answer

$x = 1$, $y = -i$.

## Limits

A complex system of size $n$ is a real one of size $2n$ with a special block shape.

## Exercises

1. The determinant of the matrix?
2. Is $\begin{bmatrix}1&i\\i&-1\end{bmatrix}$ invertible?

### Solutions

1. $2$.
2. No: the determinant is $-1 - i^2 = 0$.

## Summary

- Elimination, pivots and determinants work unchanged.
- The real form doubles the size.
