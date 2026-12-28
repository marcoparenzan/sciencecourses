# 21.1 Incidence matrices

**Question.** Which matrix describes a network of 4 points and 5 wires?

**You need:** 7.6. **You get:** graphs as matrices.

## The picture

```ndsharp
var at = new[] { new double[] { 0, 0 }, [1, 1], [2, 0], [1, -1] };
var edges = new[] { (0, 1), (1, 2), (0, 2), (0, 3), (3, 2) };
NewFigure(7, 5);
foreach (var (e, (a, b)) in edges.Index())
{
    Plot([at[a][0], at[b][0]], [at[a][1], at[b][1]], Gray, 2);
    Text((at[a][0] + at[b][0]) / 2, (at[a][1] + at[b][1]) / 2 + 0.08, $"e{e + 1}");
}
foreach (var (i, p) in at.Index()) { Plot([p[0]], [p[1]], Blue, style: "o", markerSize: 12); Text(p[0] + 0.07, p[1] + 0.07, $"{i + 1}"); }
AxisEqual(); XLim(-0.4, 2.4); YLim(-1.4, 1.4);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

One row for each edge, $-1$ at its start and $+1$ at its end. Then $(Ax)_e$ is the **difference** of $x$ along edge $e$.

$$N(A) = \text{constants}, \qquad \operatorname{rank}A = n - 1, \qquad \dim N(A^\mathsf{T}) = m - n + 1 \tag{1}$$

for a connected graph: the last are the independent **loops**.

## Compute

```ndsharp
var A = new double[5, 4];
foreach (var (e, (a, b)) in edges.Index()) { A[e, a] = -1; A[e, b] = 1; }
Console.WriteLine("A =\n" + Show(A));
Console.WriteLine($"rank {MatrixRank(A)}, loops {5 - MatrixRank(A)}");
Console.WriteLine("loops:\n" + Show(NullSpace(Transpose(A))));
```

```text
A =
[ -1   1  0   0 ]
[  0  -1  1   0 ]
[ -1   0  1   0 ]
[ -1   0  0   1 ]
[  0   0  1  -1 ]
rank 3, loops 2
loops:
[ -1  -1 ]
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
[  0   1 ]
```

## Check

```ndsharp
Check(MatrixRank(A) == 3 && NullSpace(Transpose(A)).GetLength(1) == 2, "3 and 2");
Check(Multiply(A, Ones(4)).All(v => v == 0), "constants have no differences");
Console.WriteLine("two independent loops");
```

```text
two independent loops
```

### Answer

The $5\times4$ incidence matrix, of rank 3.

## Limits

The orientation of an edge is a convention: flipping it changes a sign, not the subspaces.

## Exercises

1. Loops in a tree?
2. Rank for two separate pieces with $n$ points in all?

### Solutions

1. None.
2. $n - 2$.

## Summary

- Differences, loops and connectedness are the four subspaces.
