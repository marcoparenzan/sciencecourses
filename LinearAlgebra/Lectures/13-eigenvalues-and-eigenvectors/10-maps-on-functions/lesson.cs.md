# 13.10 Eigenvectors of maps on functions

**Question.** Which functions does the second derivative only rescale, if they vanish at 0 and $\pi$?

**You need:** 13.1, 6.7. **You get:** eigenfunctions, computed with a matrix.

## The picture

Sample a function at $n$ points: $-d^2/dx^2$ becomes a matrix with 2 on the diagonal and $-1$ beside it.

```ndsharp
int n = 50;
double h = PI / (n + 1);
var x = Arange(n).Map(k => (k + 1) * h);
var D = new double[n, n];
for (int i = 0; i < n; i++) { D[i, i] = 2 / (h * h); if (i > 0) D[i, i - 1] = D[i - 1, i] = -1 / (h * h); }
var (values, vectors) = EigSymmetric(D);
NewFigure(8, 4.5);
for (int k = 1; k <= 3; k++) Plot(x, Column(vectors, n - k), new[] { Blue, Orange, Green }[k - 1], 2, label: $"mode {k}");
Plot([0, PI], [0, 0], Gray); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$-\frac{d^2}{dx^2}\sin kx = k^2 \sin kx, \qquad \sin k0 = \sin k\pi = 0 \tag{1}$$

The eigenvalues are $1, 4, 9, \dots$ and the eigenvectors are sines: the shapes of a vibrating string.

## Compute

```ndsharp
var smallest = Arange(4).Map(k => values[n - 1 - (int)k]);
Console.WriteLine($"smallest eigenvalues of the matrix: {Show(smallest, "0.###")}");
```

```text
smallest eigenvalues of the matrix: [1 3.995 8.974 15.919]
```

## Check

```ndsharp
Check(smallest.Map(new double[] { 1, 4, 9, 16 }, (a, b) => Abs(a - b) / b).Max() < 0.01, "close to k^2");
var mode2 = Column(vectors, n - 2);
var sine = x.Map(t => Sin(2 * t));
Check(Abs(Abs(Dot(mode2, sine)) / Norm(sine) - 1) < 1e-9, "mode 2 is sin 2x");
Console.WriteLine("sines");
```

```text
sines
```

### Answer

$\sin kx$, rescaled by $-k^2$.

## Limits

The matrix only approximates the derivative: high modes are increasingly wrong.

## Exercises

1. Eigenfunctions of $d/dx$ with no boundary condition?
2. Why does the boundary condition matter?

### Solutions

1. $e^{\lambda x}$, for every $\lambda$.
2. It selects which values of $\lambda$ are allowed.

## Summary

- Functions have eigenvectors too; differential operators become matrices.
