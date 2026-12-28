# 11.8 Change of variables: the Jacobian

**Question.** Why does the area element in polar coordinates contain an $r$?

**You need:** 11.1, the derivative. **You get:** determinants in calculus.

## The picture

```ndsharp
NewFigure(10, 4.5);
Subplot(1, 2, 1);
for (int i = 0; i <= 4; i++) Plot([i * 0.5, i * 0.5], [0, PI / 2], Gray, 1);
for (int k = 0; k <= 6; k++) Plot([0, 2], [k * PI / 12, k * PI / 12], Gray, 1);
Title("grid in (r, theta)"); XLabel("r"); YLabel("theta");
Subplot(1, 2, 2);
var th = Linspace(0, PI / 2, 60);
for (int i = 1; i <= 4; i++) Plot(th.Map(t => i * 0.5 * Cos(t)), th.Map(t => i * 0.5 * Sin(t)), Gray, 1);
for (int k = 0; k <= 6; k++) Plot([0, 2 * Cos(k * PI / 12)], [0, 2 * Sin(k * PI / 12)], Gray, 1);
AxisEqual(); Title("its image");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Equal rectangles become cells that grow with the distance from the origin.

## Equations

Near a point a smooth map is almost linear: its matrix is the **Jacobian** $J$ of partial derivatives, and areas scale by $\lvert\det J\rvert$. For $x = r\cos\theta$, $y = r\sin\theta$:

$$J = \begin{bmatrix}\cos\theta & -r\sin\theta\\\sin\theta & r\cos\theta\end{bmatrix}, \qquad \det J = r \tag{1}$$

so $dx\,dy = r\,dr\,d\theta$.

## Compute

```ndsharp
double[,] J(double r, double t) => Matrix([Cos(t), -r * Sin(t)], [Sin(t), r * Cos(t)]);
foreach (var r in new[] { 0.5, 1, 2 }) Console.WriteLine($"r = {r}: det J = {Det(J(r, 0.7)):0.####}");
double area = 0; int n = 200;
for (int i = 0; i < n; i++)
    for (int k = 0; k < n; k++) area += Det(J((i + 0.5) * 2.0 / n, (k + 0.5) * 2 * PI / n)) * (2.0 / n) * (2 * PI / n);
Console.WriteLine($"disc of radius 2: {area:0.####}");
```

```text
r = 0.5: det J = 0.5
r = 1: det J = 1
r = 2: det J = 2
disc of radius 2: 12.5664
```

## Check

```ndsharp
Check(Abs(Det(J(2, 0.7)) - 2) < 1e-12, "det = r");
Check(Abs(area - 4 * PI) < 1e-6, "4 pi");
Console.WriteLine($"4 pi = {4 * PI:0.####}");
```

```text
4 pi = 12.5664
```

### Answer

Because $\det J = r$: a small rectangle $dr \times d\theta$ becomes a cell of sides $dr$ and $r\,d\theta$.

## Limits

At $r = 0$ the determinant vanishes and the coordinates are not one to one.

## Exercises

1. What is the Jacobian determinant of a linear map?
2. Of $(u,v) \mapsto (2u, 3v)$?

### Solutions

1. The determinant of its matrix, everywhere.
2. 6.

## Summary

- Locally every smooth map is a matrix.
- Its determinant is the local area factor.
