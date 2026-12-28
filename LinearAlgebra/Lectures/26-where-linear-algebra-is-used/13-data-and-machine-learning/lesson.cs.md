# 26.13 Data and machine learning

**Question.** In which direction does a cloud of points vary most?

**You need:** 10.6, 17.3, 16.2.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Fit a line or a model | design matrix | least squares (10.6) |
| Reduce the number of variables | data matrix | SVD, principal components (17.5) |
| Recommend films or products | users × items | low rank (17.5) |
| Neural networks | weight matrices | composition with a bend (3.1) |
| Training | Hessian matrix | gradient descent, eigenvalues (16.7) |

## The picture

```ndsharp
Seed(9);
var cloud = Enumerable.Range(0, 200).Select(_ => { double a = 2 * Randn(), b = 0.5 * Randn(); return new[] { a * 0.8 - b * 0.6, a * 0.6 + b * 0.8 }; }).ToArray();
double mx = cloud.Average(p => p[0]), my = cloud.Average(p => p[1]);
var X = Matrix(cloud.Map(p => new[] { p[0] - mx, p[1] - my }));
var (U, S, Vt) = Svd(X);
var first = Row(Vt, 0);
NewFigure(6, 6);
Plot(cloud.Map(p => p[0]), cloud.Map(p => p[1]), Gray, style: "o", markerSize: 3);
Arrow(first.Map(v => v * S[0] / Sqrt(199) * 2), Blue, "first component");
Arrow(Row(Vt, 1).Map(v => v * S[1] / Sqrt(199) * 2), Orange, "second");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Centre the data (subtract the mean), one point per row of $X$, and factor $X = U\Sigma V^\mathsf{T}$. The rows of $V^\mathsf{T}$ are the **principal directions**; $\sigma_k^2/(n-1)$ is the variance along them.

## Compute

```ndsharp
Console.WriteLine($"direction {Show(first, "0.###")}, share of variance {S[0] * S[0] / (S[0] * S[0] + S[1] * S[1]):0.###}");
```

```text
direction [-0.794 -0.608], share of variance 0.931
```

## Check

```ndsharp
Check(Abs(Abs(Dot(first, [0.8, 0.6])) - 1) < 0.01, "close to the direction used to build the data");
Console.WriteLine("main direction recovered");
```

```text
main direction recovered
```

### Answer

Along the first right singular vector: here close to $(0.8, 0.6)$ (the sign of a direction is arbitrary), with more than 90 % of the variance.

## Limits

Principal components find straight directions only, and depend on the units of the variables.
