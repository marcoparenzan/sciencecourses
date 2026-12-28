# 19.6 Circulant matrices and convolution

**Question.** What are the eigenvectors of a matrix that averages each sample with its neighbours, round a circle?

**You need:** 19.4, 13.1. **You get:** one basis for all shift-invariant maps.

## The picture

```ndsharp
int n = 32;
var C = new double[n, n];
for (int i = 0; i < n; i++) { C[i, i] = 0.5; C[i, (i + 1) % n] = 0.25; C[i, (i + n - 1) % n] = 0.25; }
var k = Arange(n);
var wave = k.Map(v => Cos(2 * PI * 3 * v / n));
NewFigure(8, 4);
Plot(k, wave, Blue, style: "o-", label: "a wave");
Plot(k, Multiply(C, wave), Orange, style: "o-", label: "averaged: same shape, smaller");
Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A **circulant** matrix applies the same weights at every position: $Cx = c \circledast x$. Every circulant has the Fourier waves as eigenvectors, with

$$\lambda = Fc \tag{1}$$

so convolution becomes multiplication: $F(c \circledast x) = (Fc)\odot(Fx)$.

## Compute

```ndsharp
var c = Column(C, 0);
var lambda = Spectrum(c);
Console.WriteLine($"eigenvalues at frequencies 0, 3, 16: {Cx(lambda[0], "0.####")}, {Cx(lambda[3], "0.####")}, {Cx(lambda[16], "0.####")}");
```

```text
eigenvalues at frequencies 0, 3, 16: 1, 0.9157, 0
```

## Check

```ndsharp
Seed(7);
var x = Randn(n);
var left = Spectrum(Multiply(C, x));
var right = lambda.Map(Spectrum(x), (a, b) => a * b);
Check(left.Map(right, (a, b) => (a - b).Magnitude).Max() < 1e-9, "convolution theorem");
for (int f = 0; f < n; f++) Check((lambda[f] - (0.5 + 0.5 * Cos(2 * PI * f / n))).Magnitude < 1e-9, "eigenvalue formula");
Console.WriteLine("waves are the eigenvectors");
```

```text
waves are the eigenvectors
```

### Answer

The Fourier waves, with eigenvalues $\tfrac12 + \tfrac12\cos(2\pi f/n)$.

## Limits

A filter on a signal with ends is not circulant: wrapping round must be avoided by padding.

## Exercises

1. Do two circulants commute?
2. Which frequency is removed completely?

### Solutions

1. Yes: same eigenvectors (14.9).
2. $n/2$.

## Summary

- Shift-invariant maps are diagonal in the Fourier basis.
