# 21.4 Cutting a graph with an eigenvector

**Question.** How can two communities be found in a network?

**You need:** 21.3. **You get:** the Fiedler vector.

## The picture

```ndsharp
var at = new[] { new double[] { 0, 1 }, [0, -1], [1, 0], [0.3, 0.2], [3, 0], [4, 1], [4, -1], [3.7, 0.2] };
var edges = new[] { (0, 1), (0, 3), (1, 3), (0, 2), (1, 2), (2, 3), (4, 5), (4, 6), (5, 7), (6, 7), (4, 7), (5, 6), (2, 4) };
var L = new double[8, 8];
foreach (var (a, b) in edges) { L[a, a]++; L[b, b]++; L[a, b]--; L[b, a]--; }
var (w, V) = EigSymmetric(L);
var fiedler = Column(V, 6);
NewFigure(8, 4);
foreach (var (a, b) in edges) Plot([at[a][0], at[b][0]], [at[a][1], at[b][1]], Gray, 1.5);
for (int i = 0; i < 8; i++) Plot([at[i][0]], [at[i][1]], fiedler[i] > 0 ? Blue : Orange, style: "o", markerSize: 14);
AxisEqual(); XLim(-0.5, 4.5); YLim(-1.5, 1.5);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The eigenvector of the second smallest eigenvalue minimises $x^\mathsf{T}Lx$ among $x$ with $\sum x = 0$, $|x| = 1$: neighbours get similar values. Its **signs** split the graph where few edges cross.

## Compute

```ndsharp
Console.WriteLine($"Fiedler vector {Show(fiedler, "0.##")}");
int crossing = edges.Count(e => fiedler[e.Item1] > 0 != fiedler[e.Item2] > 0);
Console.WriteLine($"edges cut: {crossing}");
```

```text
Fiedler vector [0.38 0.38 0.25 0.38 -0.25 -0.38 -0.38 -0.38]
edges cut: 1
```

## Check

```ndsharp
Check(crossing == 1, "one bridge");
Check(Arange(4).Map(i => fiedler[(int)i] > 0).Distinct().Count() == 1, "the first four together");
Console.WriteLine("two communities");
```

```text
two communities
```

### Answer

By the signs of the second eigenvector of the Laplacian.

## Limits

The cut tends to be balanced but is a heuristic: the best cut is a hard combinatorial problem.

## Exercises

1. More than two groups?
2. Sign of the whole eigenvector?

### Solutions

1. Use several eigenvectors.
2. Arbitrary: only the split matters.

## Summary

- Smooth eigenvectors draw the natural borders.
