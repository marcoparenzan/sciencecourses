# 17.6 Compressing an image

**Question.** How many numbers are needed to keep a $64\times64$ picture at rank 8?

**You need:** 17.5. **You get:** low rank, visible.

## The picture

A drawn picture: a disc, a bar and a gradient.

```ndsharp
int n = 64;
var P = new double[n, n];
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++)
    {
        P[i, j] = 0.3 * j / n;
        if (Pow(i - 22, 2) + Pow(j - 22, 2) < 196) P[i, j] = 1;
        if (i > 42 && i < 52 && j > 8 && j < 56) P[i, j] = 0.7;
    }
var (U, S, Vt) = Svd(P);
double[,] Keep(int k)
{
    var R = new double[n, n];
    for (int t = 0; t < k; t++) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) R[i, j] += S[t] * U[i, t] * Vt[t, j];
    return R;
}
NewFigure(12, 3.5);
foreach (var (index, k) in new[] { 1, 4, 8, 64 }.Index())
{
    Subplot(1, 4, index + 1);
    var R = Keep(k);
    Image(Arange(n).Map(i => Row(R, (int)i)), 0, n, 0, n, topFirst: true, min: 0, max: 1);
    AxisEqual(); Title(k == n ? "full" : $"rank {k}");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Rank $k$ needs $k$ columns $u$, $k$ rows $v$ and $k$ numbers $\sigma$:

$$k(m + n + 1) \text{ numbers instead of } mn \tag{1}$$

## Compute

```ndsharp
double total = S.Sum(s => s * s);
foreach (var k in new[] { 1, 4, 8, 16 })
    Console.WriteLine($"rank {k,2}: {k * (2 * n + 1),5} numbers, energy kept {S.Take(k).Sum(s => s * s) / total:0.0000}");
```

```text
rank  1:   129 numbers, energy kept 0.8758
rank  4:   516 numbers, energy kept 0.9811
rank  8:  1032 numbers, energy kept 0.9979
rank 16:  2064 numbers, energy kept 1.0000
```

## Check

```ndsharp
var R8 = Keep(8);
double err = Sqrt(Subtract(P, R8).Cast<double>().Sum(v => v * v));
Check(Abs(err - Sqrt(S.Skip(8).Sum(s => s * s))) < 1e-9, "error from the dropped values");
Check(8 * (2 * n + 1) == 1032, "count");
Console.WriteLine($"{n * n} -> 1032 numbers");
```

```text
4096 -> 1032 numbers
```

### Answer

1032 instead of 4096.

## Limits

Real image formats use cosine transforms (19.8), which need no basis stored for each picture.

## Exercises

1. Rank of a picture made of vertical stripes?
2. At which $k$ does (1) stop saving, for this size?

### Solutions

1. 1.
2. Above $k = 4096/129 \approx 31$.

## Summary

- A few singular values often carry most of a picture.
