# 21.6 PageRank

**Question.** How is a ranking computed when the matrix has a billion rows?

**You need:** 21.5, 13.8. **You get:** the power method on a sparse matrix.

## The picture

```ndsharp
Seed(15);
int n = 200;
var links = Enumerable.Range(0, n).Select(j => Enumerable.Range(0, 4).Select(_ => (int)(n * Pow(Rand(), 2))).Distinct().Where(i => i != j).ToArray()).ToArray();
double[] rank = Full(n, 1.0 / n);
var change = new List<double>();
for (int k = 0; k < 60; k++)
{
    var next = Full(n, 0.15 / n);
    for (int j = 0; j < n; j++)
    {
        if (links[j].Length == 0) { for (int i = 0; i < n; i++) next[i] += 0.85 * rank[j] / n; continue; }
        foreach (var i in links[j]) next[i] += 0.85 * rank[j] / links[j].Length;
    }
    change.Add(next.Map(rank, (a, b) => Abs(a - b)).Sum());
    rank = next;
}
NewFigure(8, 4.5);
Semilogy(Arange(1, 61), change.ToArray(), Blue, 2, label: "change per step");
Semilogy(Arange(1, 61), Arange(1, 61).Map(k => Pow(0.85, k)), Gray, style: "--", label: "0.85^k");
XLabel("step"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$r \leftarrow \alpha Lr + \frac{1-\alpha}{n}\mathbf 1 \tag{1}$$

One never forms the full matrix: each page sends its rank along its links. The error falls at least as $\alpha^k$, whatever $n$.

## Compute

```ndsharp
Console.WriteLine($"sum of ranks {rank.Sum():0.######}, best page {ArgMax(rank)}, its rank {rank.Max():0.####}");
Console.WriteLine($"average rank {1.0 / n}");
```

```text
sum of ranks 1, best page 0, its rank 0.0563
average rank 0.005
```

## Check

```ndsharp
Check(Abs(rank.Sum() - 1) < 1e-9, "a probability");
Check(change[^1] < Pow(0.85, 60) * 2, "fast convergence");
Console.WriteLine("sixty sparse multiplications");
```

```text
sixty sparse multiplications
```

### Answer

By repeating (1), whose cost is the number of links.

## Limits

The damping $\alpha$ is a choice; near 1 the convergence slows and the ranking becomes sensitive.

## Exercises

1. What are pages with no links out?
2. Why the random jump?

### Solutions

1. They would lose rank: spread it over all.
2. To make the steady state unique and reachable.

## Summary

- A huge eigenvector problem solved by multiplication only.
