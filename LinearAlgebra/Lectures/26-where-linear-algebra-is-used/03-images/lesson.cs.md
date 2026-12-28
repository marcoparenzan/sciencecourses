# 26.3 Images

**Question.** How are the edges of a picture found?

**You need:** 2.1, 17.6, 19.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Blur, sharpen, edges | convolution matrix | circulant maps (19.6) |
| Compression | pixel matrix | SVD and cosine transform (17.6, 19.8) |
| Removing motion blur | blur matrix | least squares, pseudoinverse (17.7) |
| Recognising faces | one column per picture | principal components (17.5) |

## The picture

```ndsharp
int n = 40;
var P = new double[n, n];
for (int i = 8; i < 30; i++) for (int j = 10; j < 32; j++) P[i, j] = 1;
var D = new double[n, n];                       // difference of neighbours
for (int i = 0; i < n; i++) { D[i, i] = -1; if (i + 1 < n) D[i, i + 1] = 1; }
var across = Multiply(P, Transpose(D)); var down = Multiply(D, P);
var edges = new double[n, n];
for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) edges[i, j] = Sqrt(across[i, j] * across[i, j] + down[i, j] * down[i, j]);
NewFigure(9, 4.5);
Subplot(1, 2, 1); Image(Arange(n).Map(i => Row(P, (int)i)), 0, n, 0, n, topFirst: true); AxisEqual(); Title("picture P");
Subplot(1, 2, 2); Image(Arange(n).Map(i => Row(edges, (int)i)), 0, n, 0, n, topFirst: true); AxisEqual(); Title("edges");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $D$ the matrix of differences of neighbouring samples, differences down the columns are $DP$ and along the rows $PD^\mathsf{T}$. The edge strength is $\sqrt{(DP)^2 + (PD^\mathsf{T})^2}$, entry by entry. The first step is linear, the second is not.

## Compute

```ndsharp
Console.WriteLine($"pixels: {n * n}, pixels on an edge: {Find(n * n, k => edges[(int)k / n, (int)k % n] > 0.5).Length}");
Console.WriteLine($"rank of the picture: {MatrixRank(P)}");
```

```text
pixels: 1600, pixels on an edge: 87
rank of the picture: 1
```

## Check

```ndsharp
Check(edges[18, 20] == 0 && edges[18, 9] > 0.5 && edges[7, 20] > 0.5, "zero inside, large on the border");
Check(MatrixRank(P) == 1, "a rectangle has rank 1");
Console.WriteLine("edges found");
```

```text
edges found
```

### Answer

By differences of neighbouring pixels, which are matrix products; where the picture is flat they are zero.

## Limits

Differences amplify noise, so real detectors smooth first.
