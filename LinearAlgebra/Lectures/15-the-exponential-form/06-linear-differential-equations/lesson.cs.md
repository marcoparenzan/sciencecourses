# 15.6 x' = Ax: the solution is e^(At)x₀

**Question.** Where is the point at $t = 1$ if $x' = y$, $y' = x$ and it starts at $(1,0)$?

**You need:** 15.5, 14.1. **You get:** linear systems of differential equations.

## The picture

```ndsharp
double[,] A = Matrix([0, 1], [1, 0]);
NewFigure(6, 6);
for (double x = -2; x <= 2; x += 0.5)
    for (double y = -2; y <= 2; y += 0.5)
    {
        var v = Multiply(A, new[] { x, y });
        Plot([x, x + 0.12 * v[0]], [y, y + 0.12 * v[1]], Gray, 1);
    }
var t = Linspace(0, 1, 60);
var path = t.Map(s => Multiply(Expm(Scale(s, A)), new double[] { 1, 0 }));
Plot(path.Map(p => p[0]), path.Map(p => p[1]), Blue, 2, label: "from (1,0)");
AxisEqual(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x' = Ax,\ x(0) = x_0 \quad\Longrightarrow\quad x(t) = e^{At}x_0 \tag{1}$$

With eigenvectors, each coordinate grows alone:

$$x(t) = \sum_k c_k e^{\lambda_k t} v_k, \qquad x_0 = \sum_k c_k v_k \tag{2}$$

Here $\lambda = \pm 1$ and $x(t) = (\cosh t, \sinh t)$.

## Compute

```ndsharp
var end = path[^1];
Console.WriteLine($"x(1) = {Show(end)}");
var numeric = Ode((s, y) => Multiply(A, y), 0, 1, [1, 0], rtol: 1e-9, atol: 1e-12);
Console.WriteLine($"by stepping: {Show(numeric.Y.Map(series => series[^1]))}");
```

```text
x(1) = [1.5431 1.1752]
by stepping: [1.5431 1.1752]
```

## Check

```ndsharp
Check(Abs(end[0] - Cosh(1)) < 1e-12 && Abs(end[1] - Sinh(1)) < 1e-12, "cosh, sinh");
Check(Abs(numeric.Y[0][^1] - end[0]) < 1e-4, "the numerical solver agrees");
Console.WriteLine("solved");
```

```text
solved
```

### Answer

At $(\cosh 1, \sinh 1) \approx (1.5431, 1.1752)$.

## Limits

Formula (1) needs constant coefficients.

## Exercises

1. Start at $(1,1)$: what path?
2. At $(1,-1)$?

### Solutions

1. $e^t(1,1)$, outward along the line.
2. $e^{-t}(1,-1)$, towards the origin.

## Summary

- Eigen-directions are the straight paths; the rest are combinations.
