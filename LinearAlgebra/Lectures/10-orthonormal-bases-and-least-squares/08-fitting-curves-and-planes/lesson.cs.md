# 10.8 Fitting curves and planes

**Question.** Can least squares, which is linear, fit a parabola?

**You need:** 10.6. **You get:** linear in the unknowns, not in the data.

## The picture

```ndsharp
double[] x = [0, 1, 2, 3], y = [1, 3, 4, 4];
var A = FromColumns(Ones(4), x, x.Map(t => t * t));
var c = Solve(Multiply(Transpose(A), A), Multiply(Transpose(A), y));
NewFigure();
var t = Linspace(-0.5, 3.5);
Plot(t, t.Map(s => c[0] + c[1] * s + c[2] * s * s), Blue, 2, label: "parabola");
Plot(x, y, Black, style: "o", markerSize: 8);
Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

```ndsharp
double[] px = [0, 1, 0, 1], py = [0, 0, 1, 1], z = [1, 3, 2, 5];
var B = FromColumns(Ones(4), px, py);
var w = Solve(Multiply(Transpose(B), B), Multiply(Transpose(B), z));
NewFigure(7, 6);
Space(5, 22, -100);
Plane(w[1], w[2], -1, -w[0], Gray, 0.35);
for (int i = 0; i < 4; i++)
{
    Point3([px[i], py[i], z[i]], Black);
    Plot3([px[i], px[i]], [py[i], py[i]], [z[i], w[0] + w[1] * px[i] + w[2] * py[i]], Orange, 2);
}
Title("best plane through four points");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-003-1.png)

## Equations

The model only needs to be linear in the **unknowns**:

$$y = c_0 + c_1 x + c_2 x^2, \qquad z = w_0 + w_1 x + w_2 y \tag{1}$$

The columns of $A$ are the functions $1, x, x^2$ sampled at the data.

## Compute

```ndsharp
Console.WriteLine("parabola: " + Show(c, "0.####"));
Console.WriteLine("plane:    " + Show(w, "0.####"));
```

```text
parabola: [1 2.5 -0.5]
plane:    [0.75 2.5 1.5]
```

## Check

```ndsharp
var r = y.Map(Multiply(A, c), (a, b) => a - b);
Console.WriteLine($"parabola residual {Norm(r):0.##E+0}");
Check(Norm(c.Map(new double[] { 1, 2.5, -0.5 }, (a, b) => a - b)) < 1e-10 && Norm(r) < 1e-10, "exact parabola");
Check(Norm(w.Map(new double[] { 0.75, 2.5, 1.5 }, (a, b) => a - b)) < 1e-10, "plane");
```

```text
parabola residual 2.63E-15
```

### Answer

Yes: $y = 1 + 2.5x - 0.5x^2$, which here passes through all four points.

## Limits

A model with the unknown in an exponent, $y = e^{kx}$, is not linear in $k$. A polynomial of high degree fits everything and predicts nothing (22.4).

## Exercises

1. How would you fit $y = a\sin x + b\cos x$?
2. Which degree interpolates four points?

### Solutions

1. Columns $\sin x_i$ and $\cos x_i$.
2. Three.

## Summary

- Any linear combination of chosen functions can be fitted.
