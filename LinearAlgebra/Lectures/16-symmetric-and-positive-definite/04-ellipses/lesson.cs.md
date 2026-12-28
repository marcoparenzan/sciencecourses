# 16.4 Ellipses and principal axes

**Question.** What are the axes of the ellipse $5x^2 + 6xy + 5y^2 = 8$?

**You need:** 16.3. **You get:** eigenvalues as sizes of an ellipse.

## The picture

```ndsharp
double[,] A = Matrix([5, 3], [3, 5]);
var (w, Q) = EigSymmetric(A);
double[] axis = [Sqrt(8 / w[0]), Sqrt(8 / w[1])];
var t = Linspace(0, 2 * PI, 200);
var points = t.Map(a => Multiply(Q, new[] { axis[0] * Cos(a), axis[1] * Sin(a) }));
NewFigure(6, 6);
Plot(points.Map(p => p[0]), points.Map(p => p[1]), Black, 2);
Arrow(Column(Q, 0).Map(v => axis[0] * v), Blue, "short axis"); Arrow(Column(Q, 1).Map(v => axis[1] * v), Orange, "long axis");
AxisEqual(); XLim(-2, 2); YLim(-2, 2); Grid(); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $A$ positive definite, $x^\mathsf{T}Ax = c$ reads $\lambda_1y_1^2 + \lambda_2y_2^2 = c$: an ellipse with half-axes

$$a_k = \sqrt{c/\lambda_k} \quad\text{along } q_k \tag{1}$$

Large eigenvalue, short axis.

## Compute

```ndsharp
Console.WriteLine($"eigenvalues {Show(w, "0.##")}, half-axes {Show(axis, "0.##")}");
```

```text
eigenvalues [8 2], half-axes [1 2]
```

## Check

```ndsharp
foreach (var p in points) Check(Abs(Dot(p, Multiply(A, p)) - 8) < 1e-9, "on the ellipse");
Check(Abs(axis[0] - 1) < 1e-9 && Abs(axis[1] - 2) < 1e-9, "1 and 2");
Console.WriteLine("half-axes 1 and 2");
```

```text
half-axes 1 and 2
```

### Answer

Half-length 1 along $(1,1)$ and 2 along $(1,-1)$.

## Limits

With eigenvalues of mixed sign the curve is a hyperbola.

## Exercises

1. Half-axes of $x^2/9 + y^2 = 1$?
2. Area of an ellipse from $\det A$?

### Solutions

1. 3 and 1.
2. $\pi c/\sqrt{\det A}$.

## Summary

- Eigenvectors are the axes; eigenvalues fix their lengths.
