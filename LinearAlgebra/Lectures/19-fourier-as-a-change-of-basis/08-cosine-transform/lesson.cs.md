# 19.8 Cosine transform and image compression

**Question.** How well is an $8\times8$ block described by a few of its cosine coefficients?

**You need:** 19.4, 17.6. **You get:** the idea inside picture compression.

## The picture

The 64 patterns of the basis, each a product of two sampled cosines.

```ndsharp
var D = new double[8, 8];
for (int k = 0; k < 8; k++)
    for (int j = 0; j < 8; j++) D[k, j] = Sqrt((k == 0 ? 1.0 : 2.0) / 8) * Cos(PI * (j + 0.5) * k / 8);
NewFigure(7, 7);
var sheet = new double[71, 71];
for (int u = 0; u < 8; u++)
    for (int v = 0; v < 8; v++)
        for (int i = 0; i < 8; i++)
            for (int j = 0; j < 8; j++) sheet[u * 9 + i, v * 9 + j] = D[u, i] * D[v, j];
Image(Arange(71).Map(i => Row(sheet, (int)i)), 0, 71, 0, 71, topFirst: true);
for (int g = 1; g < 8; g++)
{
    double e = 9 * g - 1;
    Polygon([e, e + 1, e + 1, e], [0, 0, 71, 71], "#ffffff", 1);
    Polygon([0, 71, 71, 0], [71 - e - 1, 71 - e - 1, 71 - e, 71 - e], "#ffffff", 1);
}
AxisEqual(); Title("the 64 cosine patterns");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With the orthogonal matrix $D$ of sampled cosines, a block $B$ has coefficients

$$C = DBD^\mathsf{T}, \qquad B = D^\mathsf{T}CD \tag{1}$$

Smooth blocks have their weight in the few low-frequency entries.

## Compute

```ndsharp
var B = new double[8, 8];
for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) B[i, j] = 100 + 10 * i + 5 * j + (i > 4 && j > 4 ? 20 : 0);
var C = Multiply(Multiply(D, B), Transpose(D));
double Error(int keep)
{
    var K = new double[8, 8];
    for (int u = 0; u < keep; u++) for (int v = 0; v < keep; v++) K[u, v] = C[u, v];
    var back = Multiply(Multiply(Transpose(D), K), D);
    return Sqrt(Subtract(back, B).Cast<double>().Sum(x => x * x) / 64);
}
foreach (var keep in new[] { 1, 2, 4, 8 }) Console.WriteLine($"{keep * keep,2} coefficients: rms error {Error(keep):0.###}");
```

```text
 1 coefficients: rms error 30.258
 4 coefficients: rms error 4.531
16 coefficients: rms error 2.943
64 coefficients: rms error 0
```

## Check

```ndsharp
Check(Subtract(Multiply(D, Transpose(D)), Identity(8)).Cast<double>().All(v => Abs(v) < 1e-12), "orthogonal");
Check(Error(8) < 1e-9 && Error(4) < Error(2) && Error(4) < 4, "few coefficients are enough");
Console.WriteLine("most of the block in a few numbers");
```

```text
most of the block in a few numbers
```

### Answer

With 16 of the 64 coefficients the error is a few grey levels out of 255.

## Limits

Real formats also quantise the coefficients and code them compactly; sharp edges suffer most.

## Exercises

1. What is $C_{00}$?
2. Why cosines and not the DFT?

### Solutions

1. Eight times the mean of the block.
2. Cosines avoid the jump a periodic extension would create at the edges.

## Summary

- A good basis puts the information in few coordinates.
