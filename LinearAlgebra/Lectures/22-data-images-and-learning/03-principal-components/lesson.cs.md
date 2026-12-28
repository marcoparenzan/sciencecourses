# 22.3 Principal components

**Question.** Four measurements per item: how many numbers really vary?

**You need:** 22.2, 17.5. **You get:** dimension reduction.

## The picture

```ndsharp
Seed(17);
var data = Matrix(Arange(150).Map(_ => { double a = Randn(), b = Randn();
    return new[] { 2 * a + 0.1 * Randn(), a + b + 0.1 * Randn(), -a + 2 * b + 0.1 * Randn(), b + 0.1 * Randn() }; }));
var means = Arange(4).Map(j => Column(data, (int)j).Average());
var X = Matrix(Arange(150).Map(i => Row(data, (int)i).Map(means, (v, m) => v - m)));
var (U, S, Vt) = Svd(X);
var share = S.Map(s => s * s / S.Sum(v => v * v));
NewFigure(10, 4.5);
Subplot(1, 2, 1); Bar([1, 2, 3, 4], share, color: Blue); Title("share of variance");
Subplot(1, 2, 2); Plot(Column(U, 0).Map(v => v * S[0]), Column(U, 1).Map(v => v * S[1]), Gray, style: "o", markerSize: 3); AxisEqual(); Title("first two components");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$X = U\Sigma V^\mathsf{T}$: the columns of $U\Sigma$ are the coordinates of the items in the principal directions, and keeping $k$ of them loses a share

$$\frac{\sigma_{k+1}^2 + \cdots}{\sigma_1^2 + \cdots} \tag{1}$$

## Compute

```ndsharp
Console.WriteLine($"shares {Show(share, "0.####")}");
Console.WriteLine($"two components keep {share[0] + share[1]:0.####}");
```

```text
shares [0.6246 0.3738 0.0008 0.0008]
two components keep 0.9984
```

## Check

```ndsharp
Check(share[0] + share[1] > 0.98 && share[2] < 0.01, "two directions carry it");
Console.WriteLine("four measurements, two quantities");
```

```text
four measurements, two quantities
```

### Answer

Two: the data were built from two hidden numbers plus small noise.

## Limits

Deciding "how many" needs a judgement about noise; components need not have a meaning.

## Exercises

1. What if one variable is multiplied by 1000?
2. Are the component scores correlated?

### Solutions

1. It dominates the first component.
2. No.

## Summary

- Few directions often explain most of the variation.
