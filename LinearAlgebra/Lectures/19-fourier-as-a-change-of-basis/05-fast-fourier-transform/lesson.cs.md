# 19.5 The fast Fourier transform as a factorisation

**Question.** How can a $1024\times1024$ multiplication cost only a few thousand operations?

**You need:** 19.4, 5.6. **You get:** the FFT as a product of sparse matrices.

## The picture

```ndsharp
var sizes = Arange(1, 17).Map(p => Pow(2, p));
NewFigure(7, 4.5);
Loglog(sizes, sizes.Map(n => n * n), Orange, 2, label: "matrix: n²");
Loglog(sizes, sizes.Map(n => n / 2 * Log2(n)), Blue, 2, label: "FFT: (n/2) log2 n");
XLabel("n"); YLabel("multiplications"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Sort the samples into even and odd. With $D = \mathrm{diag}(1, \omega, \omega^2, \dots)$, $\omega = e^{-2\pi i/n}$:

$$F_n = \begin{bmatrix}I & D\\ I & -D\end{bmatrix}\begin{bmatrix}F_{n/2} & 0\\ 0 & F_{n/2}\end{bmatrix} P_{\text{even, odd}} \tag{1}$$

Repeat on each half.

## Compute

```ndsharp
int n = 8, h = 4;
var B = new Complex[n, n]; var Fh = new Complex[n, n]; var P = new Complex[n, n];
var small = DftMatrix(h);
for (int i = 0; i < h; i++)
{
    var w = Complex.FromPolarCoordinates(1, -2 * PI * i / n);
    B[i, i] = 1; B[i, i + h] = w; B[i + h, i] = 1; B[i + h, i + h] = -w;
    for (int j = 0; j < h; j++) { Fh[i, j] = small[i, j]; Fh[i + h, j + h] = small[i, j]; }
    P[i, 2 * i] = 1; P[i + h, 2 * i + 1] = 1;
}
var product = Multiply(B, Multiply(Fh, P));
Console.WriteLine($"n = 1024: matrix {1024 * 1024}, FFT {512 * 10}");
```

```text
n = 1024: matrix 1048576, FFT 5120
```

## Check

```ndsharp
Check(Subtract(product, DftMatrix(n)).Cast<Complex>().All(z => z.Magnitude < 1e-12), "factorisation (1)");
Console.WriteLine("F8 is a product of sparse factors");
```

```text
F8 is a product of sparse factors
```

### Answer

The matrix factors into $\log_2 n$ layers, each with two entries per row: about 5120 multiplications instead of a million.

## Limits

This version needs a power of two; other factorisations handle other sizes.

## Exercises

1. Non-zeros per row of each butterfly factor?
2. How many layers for $n = 4096$?

### Solutions

1. Two.
2. 12.

## Summary

- The FFT is a factorisation, not a different transform.
