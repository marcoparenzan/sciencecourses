# 10.7 Fitting a line, seen in both pictures

**Question.** In the picture of 10.6 the errors are vertical bars. Where is the error in the column picture?

**You need:** 10.6, 4.2. **You get:** regression as a projection in data space.

## The picture

The data are **one arrow** in $\mathbb{R}^4$, and the columns of $A$ are two more. We cannot draw four dimensions; here is the same with three points $(0,1)$, $(1,4)$, $(2,4)$:

```ndsharp
double[,] A = Matrix([1, 0], [1, 1], [1, 2]);
double[] y = [1, 4, 4];
var c = Solve(Multiply(Transpose(A), A), Multiply(Transpose(A), y));
var p = Multiply(A, c);
NewFigure(7, 6);
Space(5, 18, -20);
Plane(1, -2, 1, 0, Gray, 0.35);
Arrow3(Column(A, 0), Blue, label: "ones"); Arrow3(Column(A, 1), Orange, label: "x");
Arrow3(y, Black, label: "data y"); Arrow3(p, Green, label: "fit p");
Plot3([p[0], y[0]], [p[1], y[1]], [p[2], y[2]], Black, 2, "--");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$y = \underbrace{A\hat x}_{p,\ \text{in } C(A)} + \underbrace{e}_{\perp\, C(A)} \tag{1}$$

The vertical bars of the plot are the **components** of the single arrow $e$. Pythagoras splits the data: $\lVert y\rVert^2 = \lVert p\rVert^2 + \lVert e\rVert^2$.

## Compute

```ndsharp
var e = y.Map(p, (a, b) => a - b);
Console.WriteLine($"p = {Show(p, "0.####")}");
Console.WriteLine($"e = {Show(e, "0.####")}");
Console.WriteLine("A^T e = " + Show(Multiply(Transpose(A), e), "0.####"));
```

```text
p = [1.5 3 4.5]
e = [-0.5 1 -0.5]
A^T e = [0 0]
```

## Check

```ndsharp
Console.WriteLine($"{Dot(y, y):0.####} = {Dot(p, p):0.####} + {Dot(e, e):0.####}");
Check(Norm(Multiply(Transpose(A), e)) < 1e-10 && Abs(Dot(y, y) - Dot(p, p) - Dot(e, e)) < 1e-10, "right triangle");
```

```text
33 = 31.5 + 1.5
```

### Answer

It is the single arrow $e$ from the fit $p$ to the data $y$, at right angles to the plane of the columns.

## Limits

The statistics of regression reads the same split: explained and unexplained variation (22.2).

## Exercises

1. When is $e = 0$?
2. What is the dimension of the space where $e$ lives, with $n$ points and a line?

### Solutions

1. When the points are on a line.
2. $n - 2$.

## Summary

- Rows: points and vertical errors. Columns: one data arrow and its projection.
