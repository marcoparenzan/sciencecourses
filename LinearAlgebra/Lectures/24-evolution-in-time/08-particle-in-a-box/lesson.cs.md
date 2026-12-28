# 24.8 From a chain of sites to the particle in a box

**Question.** Which energies can a particle confined to a segment have?

**You need:** 24.4, 13.10. **You get:** quantisation from a matrix.

## The picture

```ndsharp
int n = 120;
double L = 1, h = L / (n + 1);
var x = Arange(n).Map(k => (k + 1) * h);
var H = new double[n, n];
for (int i = 0; i < n; i++) { H[i, i] = 1 / (h * h); if (i > 0) H[i, i - 1] = H[i - 1, i] = -0.5 / (h * h); }
var (E, V) = EigSymmetric(H);
NewFigure(8, 4.5);
for (int k = 1; k <= 3; k++) Plot(x, Column(V, n - k).Map(v => v * v / h), new[] { Blue, Orange, Green }[k - 1], 2, label: $"level {k}");
XLabel("x"); YLabel("probability density"); Legend("upper right"); YLim(0, 3);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $\hbar = m = 1$, $H = -\tfrac12 d^2/dx^2$ on $[0, L]$ with $\psi = 0$ at the ends:

$$E_k = \frac{k^2\pi^2}{2L^2}, \qquad \psi_k = \sqrt{2/L}\,\sin\frac{k\pi x}{L} \tag{1}$$

The matrix is a chain of sites, each coupled to its neighbours.

## Compute

```ndsharp
var lowest = Arange(4).Map(k => E[n - 1 - (int)k]);
Console.WriteLine($"matrix: {Show(lowest, "0.##")}");
Console.WriteLine($"exact:  {Show(Arange(1, 5).Map(k => k * k * PI * PI / 2), "0.##")}");
```

```text
matrix: [4.93 19.73 44.39 78.89]
exact:  [4.93 19.74 44.41 78.96]
```

## Check

```ndsharp
for (int k = 1; k <= 4; k++) Check(Abs(E[n - k] / (k * k * PI * PI / 2) - 1) < 0.002, "k^2");
Console.WriteLine("discrete energies, growing as k^2");
```

```text
discrete energies, growing as k^2
```

### Answer

Only $E_k = k^2\pi^2/2L^2$, that is $\hbar^2k^2\pi^2/2mL^2$.

## Limits

The matrix has finitely many sites: only levels far below the highest are accurate.

## Exercises

1. Effect of doubling $L$?
2. Nodes of level $k$ inside the box?

### Solutions

1. Energies divided by 4.
2. $k - 1$.

## Summary

- Confinement selects the waves that fit.
