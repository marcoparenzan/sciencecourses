# 2.2 What "linear" means: grids stay grids, the origin stays put

**Question.** Three rules move the plane: $f(x,y) = (2x - y,\; x + y)$, $g(x,y) = (x + 2,\; y)$ and $h(x,y) = (x,\; y + x^2/4)$. Which of them is a matrix?

**You need:** 2.1. **You get:** the test that tells which movements a matrix can describe.

## The picture

```ndsharp
void Draw(Func<double, double, (double, double)> map, string title)
{
    double[] t = Linspace(-3, 3, 61);
    for (int k = -3; k <= 3; k++)
    {
        var p = t.Map(s => map(k, s)); var q = t.Map(s => map(s, k));
        Plot(p.Map(v => v.Item1), p.Map(v => v.Item2), Gray, 0.8);
        Plot(q.Map(v => v.Item1), q.Map(v => v.Item2), Gray, 0.8);
    }
    var o = map(0, 0);
    Plot([o.Item1], [o.Item2], Black, style: "o", markerSize: 8);
    AxisEqual(); XLim(-6, 6); YLim(-6, 6); Title(title);
}

NewFigure(12, 4);
Subplot(1, 3, 1); Draw((x, y) => (2 * x - y, x + y), "f");
Subplot(1, 3, 2); Draw((x, y) => (x + 2, y), "g");
Subplot(1, 3, 3); Draw((x, y) => (x, y + x * x / 4), "h");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The black dot is where the origin lands. Under $f$ the lines stay straight and evenly spaced and the origin stays. Under $g$ the origin moves. Under $h$ lines bend.

## Equations

A movement $T$ is **linear** when it keeps the two operations of 1.2:

$$T(u + v) = T(u) + T(v) \tag{1}$$
$$T(t\,v) = t\,T(v) \tag{2}$$

Taking $t = 0$ in (2) gives $T(0) = 0$: **the origin cannot move**. Every linear movement of the plane is a matrix, because (1) and (2) give $T(x e_1 + y e_2) = x\,T(e_1) + y\,T(e_2)$.

## Compute

Test (1) and (2) on two arrows:

```ndsharp
double[] F(double[] v) => [2 * v[0] - v[1], v[0] + v[1]];
double[] G(double[] v) => [v[0] + 2, v[1]];
double[] H(double[] v) => [v[0], v[1] + v[0] * v[0] / 4];

bool IsLinear(Func<double[], double[]> T)
{
    double[] u = [1, 2], v = [-3, 1];
    var sum = T(u.Map(v, (a, b) => a + b));
    var parts = T(u).Map(T(v), (a, b) => a + b);
    var scaled = T(u.Map(a => 3 * a));
    var times = T(u).Map(a => 3 * a);
    return Norm(sum.Map(parts, (a, b) => a - b)) < 1e-12 && Norm(scaled.Map(times, (a, b) => a - b)) < 1e-12;
}
Console.WriteLine($"f: {IsLinear(F)}, g: {IsLinear(G)}, h: {IsLinear(H)}");
```

```text
f: True, g: False, h: False
```

## Check

For $f$, the matrix made of the images of the basis arrows gives the same results everywhere:

```ndsharp
double[,] A = FromColumns(F([1, 0]), F([0, 1]));
Console.WriteLine(Show(A));
Seed(3);
for (int i = 0; i < 100; i++)
{
    var v = Randn(2);
    Check(Norm(F(v).Map(Multiply(A, v), (a, b) => a - b)) < 1e-12, "f is A");
}
Check(IsLinear(F) && !IsLinear(G) && !IsLinear(H), "only f");
```

```text
[ 2  -1 ]
[ 1   1 ]
```

### Answer

Only $f$, with matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$.

## Limits

A test on two arrows can show that a rule is **not** linear; it cannot prove that it is. The proof is the algebra of (1) and (2) for all vectors. The word "linear" is stricter than in school: the line $y = x + 2$ is not a linear function here.

## Exercises

1. Is $T(x,y) = (y, x)$ linear?
2. Is $T(x,y) = (xy, 0)$?

### Solutions

1. Yes: it is the matrix $\begin{bmatrix}0&1\\1&0\end{bmatrix}$.
2. No: $T(2,2) = (4, 0)$, not $2\,T(1,1) = (2, 0)$.

## Summary

- Linear: sums and multiples are preserved.
- The origin stays, grid lines stay straight, parallel and evenly spaced.
- Exactly the linear movements are matrices.
