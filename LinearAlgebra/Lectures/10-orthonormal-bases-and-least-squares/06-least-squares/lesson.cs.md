# 10.6 When there is no solution: least squares

**Question.** Which line $y = c + dx$ best fits the points $(0,1)$, $(1,3)$, $(2,4)$, $(3,4)$?

**You need:** 9.4. **You get:** the best answer to an impossible system.

## The picture

```ndsharp
double[] x = [0, 1, 2, 3], y = [1, 3, 4, 4];
double[,] A = FromColumns(Ones(4), x);
var c = Solve(Multiply(Transpose(A), A), Multiply(Transpose(A), y));
NewFigure();
Plot(Linspace(-0.5, 3.5), Linspace(-0.5, 3.5).Map(t => c[0] + c[1] * t), Blue, 2, label: "best line");
for (int i = 0; i < 4; i++) Plot([x[i], x[i]], [y[i], c[0] + c[1] * x[i]], Orange, 2);
Plot(x, y, Black, style: "o", markerSize: 8, label: "data");
Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Four equations $c + d x_i = y_i$ in two unknowns: no solution. Minimise the sum of squares of the **residuals**:

$$\lVert A\hat x - y\rVert^2 = \sum_i (c + d x_i - y_i)^2 \tag{1}$$

The minimum solves $A^\mathsf{T}A\hat x = A^\mathsf{T}y$.

## Compute

```ndsharp
Console.WriteLine("A^T A =\n" + Show(Multiply(Transpose(A), A)));
Console.WriteLine($"c = {c[0]:0.####}, d = {c[1]:0.####}");
var residual = y.Map(Multiply(A, c), (a, b) => a - b);
Console.WriteLine($"residuals {Show(residual, "0.##")}, sum of squares {Dot(residual, residual):0.####}");
```

```text
A^T A =
[ 4   6 ]
[ 6  14 ]
c = 1.5, d = 1
residuals [-0.5 0.5 0.5 -0.5], sum of squares 1
```

## Check

Any nearby line does worse:

```ndsharp
double Loss(double a, double b) => x.Map(y, (s, v) => Pow(a + b * s - v, 2)).Sum();
foreach (var (da, db) in new[] { (0.1, 0.0), (-0.1, 0), (0, 0.1), (0, -0.1) })
    Check(Loss(c[0] + da, c[1] + db) > Loss(c[0], c[1]), "worse");
Check(Abs(c[0] - 1.5) < 1e-12 && Abs(c[1] - 1) < 1e-12 && Abs(Loss(1.5, 1) - 1) < 1e-12, "y = 1.5 + x");
Console.WriteLine("minimum");
```

```text
minimum
```

### Answer

$y = 1.5 + x$, with a sum of squared residuals of 1.

## Limits

Squares give much weight to outliers, and only vertical errors are counted here.

## Exercises

1. What best constant fits the same data?
2. What do the residuals of a line with intercept sum to?

### Solutions

1. The mean, 3.
2. Zero: they are orthogonal to the column of ones.

## Summary

- No solution: project $b$ onto the column space.
