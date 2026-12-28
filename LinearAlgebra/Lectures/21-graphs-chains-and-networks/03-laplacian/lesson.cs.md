# 21.3 The graph Laplacian

**Question.** What do the eigenvalues of $A^\mathsf{T}A$ say about a graph?

**You need:** 21.1, 16.8. **You get:** connectivity from the spectrum.

## The picture

```ndsharp
int n = 12;
double[,] Laplacian((int, int)[] edges)
{
    var L = new double[n, n];
    foreach (var (a, b) in edges) { L[a, a]++; L[b, b]++; L[a, b]--; L[b, a]--; }
    return L;
}
var path = Arange(n - 1).Map(i => ((int)i, (int)i + 1));
var cycle = path.Append((n - 1, 0)).ToArray();
var split = path.Where(e => e.Item1 != 5).ToArray();
NewFigure(8, 4.5);
foreach (var (name, e, color) in new[] { ("path", path, Blue), ("cycle", cycle, Orange), ("two pieces", split, Green) })
    Plot(Arange(n), EigSymmetric(Laplacian(e)).Values.Reverse().ToArray(), color, style: "o-", label: name);
XLabel("index"); YLabel("eigenvalue"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$x^\mathsf{T}Lx = \sum_{\text{edges}} (x_a - x_b)^2 \ge 0 \tag{1}$$

The multiplicity of the eigenvalue 0 is the number of **pieces**. The second smallest eigenvalue measures how well connected the graph is.

## Compute

```ndsharp
foreach (var (name, e) in new[] { ("path", path), ("cycle", cycle), ("two pieces", split) })
{
    var w = EigSymmetric(Laplacian(e)).Values;
    Console.WriteLine($"{name,-10} zeros {w.Count(v => Abs(v) < 1e-9)}, second smallest {w[^2]:0.####}");
}
```

```text
path       zeros 1, second smallest 0.0681
cycle      zeros 1, second smallest 0.2679
two pieces zeros 2, second smallest 0
```

## Check

```ndsharp
Check(EigSymmetric(Laplacian(split)).Values.Count(v => Abs(v) < 1e-9) == 2, "two pieces");
Check(EigSymmetric(Laplacian(cycle)).Values[^2] > EigSymmetric(Laplacian(path)).Values[^2], "the cycle is better connected");
Console.WriteLine("zero counts the pieces");
```

```text
zero counts the pieces
```

### Answer

How many pieces it has, and how tightly each hangs together.

## Limits

Different graphs can have the same spectrum.

## Exercises

1. $L$ times the constant vector?
2. $\operatorname{tr}L$?

### Solutions

1. 0.
2. Twice the number of edges.

## Summary

- The Laplacian is the second difference on a graph.
