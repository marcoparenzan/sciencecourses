# 14.5 When diagonalisation fails

**Question.** Why can $\begin{bmatrix}3&1\\0&3\end{bmatrix}$ not be diagonalised?

**You need:** 13.7, 14.1. **You get:** the obstruction, and what is near it.

## The picture

Make the eigenvalues slightly different, $3$ and $3+\varepsilon$: the two eigenvectors close up.

```ndsharp
NewFigure(6, 4.5);
foreach (var (e, color) in new[] { (2.0, Blue), (0.7, Orange), (0.2, Green) })
{
    var v = new[] { 1.0, e };
    Arrow(v.Map(x => 2 * x / Norm(v)), color, $"ε = {e}");
}
Arrow(2, 0, Black, label: "first eigenvector");
AxisEqual(); XLim(0, 2.5); YLim(-0.2, 2.2); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

If $A = S\,3I\,S^{-1}$ then $A = 3I$. Our matrix is not $3I$, so no $S$ exists. It is $3I + N$ with

$$N = \begin{bmatrix}0&1\\0&0\end{bmatrix}, \qquad N^2 = 0 \tag{1}$$

## Compute

```ndsharp
foreach (var e in new[] { 1e-1, 1e-4, 1e-7 })
{
    var S = FromColumns([1, 0], [1, e]);
    Console.WriteLine($"ε = {e:0E0}: largest entry of S^-1 = {Inverse(S).Cast<double>().Max(Math.Abs):0E0}");
}
```

```text
ε = 1E-1: largest entry of S^-1 = 1E1
ε = 1E-4: largest entry of S^-1 = 1E4
ε = 1E-7: largest entry of S^-1 = 1E7
```

## Check

```ndsharp
double[,] A = Matrix([3, 1], [0, 3]);
var N = Subtract(A, Scale(3, Identity(2)));
Check(Multiply(N, N).Cast<double>().All(v => v == 0), "N^2 = 0");
Check(NullSpace(N).GetLength(1) == 1, "one eigenvector only");
Console.WriteLine("not diagonalisable");
```

```text
not diagonalisable
```

### Answer

Its only eigenvalue is 3 but it keeps one direction: there are not two independent eigenvectors.

## Limits

An arbitrarily small change makes it diagonalisable, but with a nearly singular $S$: the numbers become useless before the theory does.

## Exercises

1. $A^k$ using (1)?
2. Is $\begin{bmatrix}3&1\\0&4\end{bmatrix}$ diagonalisable?

### Solutions

1. $3^kI + k3^{k-1}N$.
2. Yes: distinct eigenvalues.

## Summary

- Defective matrices are limits of nearly parallel eigenvectors.
