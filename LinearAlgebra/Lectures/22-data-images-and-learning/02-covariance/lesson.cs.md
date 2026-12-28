# 22.2 Covariance

**Question.** Do height and weight go together, and how strongly?

**You need:** 22.1, 16.4. **You get:** the covariance matrix as an ellipse.

## The picture

```ndsharp
Seed(16);
var data = Enumerable.Range(0, 300).Select(_ => { double h = 170 + 8 * Randn(); return new[] { h, 68 + 0.8 * (h - 170) + 5 * Randn() }; }).ToArray();
double mh = data.Average(p => p[0]), mw = data.Average(p => p[1]);
var X = Matrix(data.Map(p => new[] { p[0] - mh, p[1] - mw }));
var C = Scale(1.0 / 299, Multiply(Transpose(X), X));
var (w, Q) = EigSymmetric(C);
var t = Linspace(0, 2 * PI, 200);
var ellipse = t.Map(a => Multiply(Q, new[] { 2 * Sqrt(w[0]) * Cos(a), 2 * Sqrt(w[1]) * Sin(a) }));
NewFigure(6, 6);
Plot(data.Map(p => p[0]), data.Map(p => p[1]), Gray, style: "o", markerSize: 3);
Plot(ellipse.Map(p => mh + p[0]), ellipse.Map(p => mw + p[1]), Blue, 2, label: "two standard deviations");
XLabel("height, cm"); YLabel("weight, kg"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $X$ centred,

$$C = \frac{X^\mathsf{T}X}{n - 1}, \qquad r = \frac{C_{12}}{\sqrt{C_{11}C_{22}}} \tag{1}$$

$C$ is symmetric and positive semidefinite; its eigenvectors are the axes of the cloud.

## Compute

```ndsharp
double r = C[0, 1] / Sqrt(C[0, 0] * C[1, 1]);
Console.WriteLine("C =\n" + Show(C, "0.##"));
Console.WriteLine($"correlation {r:0.###}");
```

```text
C =
[ 67.35  50.63 ]
[ 50.63   59.7 ]
correlation 0.799
```

## Check

```ndsharp
Check(w[1] > 0, "positive definite");
Check(r > 0.7 && r < 0.85, "strong positive, near the value built in");
Console.WriteLine("they go together");
```

```text
they go together
```

### Answer

Yes: the correlation is about 0.8, the cosine of the angle between the centred columns.

## Limits

Invented data. Correlation sees straight-line association only, and says nothing about causes.

## Exercises

1. $C$ for independent variables?
2. Correlation if weight is in pounds?

### Solutions

1. Nearly diagonal.
2. Unchanged.

## Summary

- Covariance is the shape of the cloud.
