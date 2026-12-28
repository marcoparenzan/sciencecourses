# 16.8 The Rayleigh quotient

**Question.** What is the largest value of $x^\mathsf{T}Ax$ on the unit circle?

**You need:** 16.2. **You get:** eigenvalues as maxima.

## The picture

```ndsharp
double[,] A = Matrix([3, 1], [1, 2]);
var (w, Q) = EigSymmetric(A);
var th = Linspace(0, 360, 361);
double R(double[] x) => Dot(x, Multiply(A, x)) / Dot(x, x);
var values = th.Map(d => R([Cos(Radians(d)), Sin(Radians(d))]));
NewFigure(8, 4.5);
Plot(th, values, Blue, 2);
Plot([0, 360], [w[0], w[0]], Orange, style: "--", label: "largest eigenvalue");
Plot([0, 360], [w[1], w[1]], Green, style: "--", label: "smallest eigenvalue");
XLabel("direction, degrees"); Legend("upper right"); YLim(1, 4.5);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$R(x) = \frac{x^\mathsf{T}Ax}{x^\mathsf{T}x}, \qquad \lambda_{\min} \le R(x) \le \lambda_{\max} \tag{1}$$

because in eigen-coordinates $R$ is a weighted average of the eigenvalues. The extremes are reached at the eigenvectors, where the slope is zero.

## Compute

```ndsharp
Console.WriteLine($"max {values.Max():0.####}, min {values.Min():0.####}");
Console.WriteLine($"eigenvalues {Show(w, "0.####")}");
```

```text
max 3.618, min 1.382
eigenvalues [3.618 1.382]
```

## Check

```ndsharp
Check(Abs(values.Max() - w[0]) < 1e-3 && Abs(values.Min() - w[1]) < 1e-3, "extremes");
Check(Abs(R(Column(Q, 0)) - w[0]) < 1e-9, "reached at the eigenvector");
Console.WriteLine("largest value = largest eigenvalue");
```

```text
largest value = largest eigenvalue
```

### Answer

The largest eigenvalue, $(5+\sqrt5)/2 \approx 3.618$.

## Limits

For non-symmetric matrices the quotient sees only the symmetric part.

## Exercises

1. An error of order $\epsilon$ in $x$ near an eigenvector: what error in $R$?
2. Maximum of $R$ for $\mathrm{diag}(1,5,2)$?

### Solutions

1. Of order $\epsilon^2$.
2. 5.

## Summary

- Eigenvalues solve optimisation problems.
