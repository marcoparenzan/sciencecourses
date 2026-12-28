# 17.1 A circle becomes an ellipse

**Question.** What are the longest and shortest radius of the image of the unit circle under $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 2.1, 16.4. **You get:** singular values, seen.

## The picture

```ndsharp
double[,] A = Matrix([3, 0], [4, 5]);
var t = Linspace(0, 2 * PI, 721);
var image = t.Map(a => Multiply(A, new[] { Cos(a), Sin(a) }));
var (U, S, Vt) = Svd(A);
NewFigure(6, 6);
Circle();
Plot(image.Map(p => p[0]), image.Map(p => p[1]), Black, 2);
Arrow(Column(U, 0).Map(v => S[0] * v), Blue, "longest"); Arrow(Column(U, 1).Map(v => S[1] * v), Orange, "shortest");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The image of the unit circle under any matrix is an ellipse (possibly flat). Its half-axes are the **singular values** $\sigma_1 \ge \sigma_2 \ge 0$:

$$\sigma_1 = \max_{|x|=1} |Ax|, \qquad \sigma_2 = \min_{|x|=1}|Ax| \quad (2\times2) \tag{1}$$

Since $|Ax|^2 = x^\mathsf{T}(A^\mathsf{T}A)x$, the $\sigma_k^2$ are the eigenvalues of $A^\mathsf{T}A$.

## Compute

```ndsharp
var lengths = image.Map(Norm);
Console.WriteLine($"longest {lengths.Max():0.####}, shortest {lengths.Min():0.####}");
Console.WriteLine($"singular values {Show(S)}");
```

```text
longest 6.7082, shortest 2.2361
singular values [6.7082 2.2361]
```

## Check

```ndsharp
Check(Abs(S[0] - 3 * Sqrt(5)) < 1e-9 && Abs(S[1] - Sqrt(5)) < 1e-9, "3 sqrt5 and sqrt5");
Check(Abs(lengths.Max() - S[0]) < 1e-3 && Abs(lengths.Min() - S[1]) < 1e-3, "the circle agrees");
Check(Abs(S[0] * S[1] - Abs(Det(A))) < 1e-9, "area factor");
Console.WriteLine("half-axes of the ellipse");
```

```text
half-axes of the ellipse
```

### Answer

$3\sqrt5 \approx 6.708$ and $\sqrt5 \approx 2.236$.

## Limits

These are not the eigenvalues, which here are 3 and 5.

## Exercises

1. Singular values of a rotation?
2. Of a projection onto a line?

### Solutions

1. $1, 1$.
2. $1, 0$.

## Summary

- Every matrix turns circles into ellipses; the half-axes are its singular values.
