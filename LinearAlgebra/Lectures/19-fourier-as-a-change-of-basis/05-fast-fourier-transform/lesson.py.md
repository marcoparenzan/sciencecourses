# 19.5 The fast Fourier transform as a factorisation

**Question.** How can a $1024\times1024$ multiplication cost only a few thousand operations?

**You need:** 19.4, 5.6. **You get:** the FFT as a product of sparse matrices.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
```

```python
sizes = 2.0 ** np.arange(1, 17)
plt.figure(figsize=(7, 4.5))
plt.loglog(sizes, sizes * sizes, color=ORANGE, linewidth=2, label='matrix: n²')
plt.loglog(sizes, sizes / 2 * np.log2(sizes), color=BLUE, linewidth=2, label='FFT: (n/2) log2 n')
plt.xlabel('n'); plt.ylabel('multiplications'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Sort the samples into even and odd. With $D = \mathrm{diag}(1, \omega, \omega^2, \dots)$, $\omega = e^{-2\pi i/n}$:

$$F_n = \begin{bmatrix}I & D\\ I & -D\end{bmatrix}\begin{bmatrix}F_{n/2} & 0\\ 0 & F_{n/2}\end{bmatrix} P_{\text{even, odd}} \tag{1}$$

Repeat on each half.

## Compute

```python
n, h = 8, 4
B = np.zeros((n, n), dtype=complex)
Fh = np.zeros((n, n), dtype=complex)
P = np.zeros((n, n))
small = np.fft.fft(np.eye(h))
for i in range(h):
    w = np.exp(-2j * np.pi * i / n)
    B[i, i] = 1; B[i, i + h] = w; B[i + h, i] = 1; B[i + h, i + h] = -w
    Fh[i, :h] = small[i]; Fh[i + h, h:] = small[i]
    P[i, 2 * i] = 1; P[i + h, 2 * i + 1] = 1
product = B @ Fh @ P
print(f'n = 1024: matrix {1024 * 1024}, FFT {512 * 10}')
```

```text
n = 1024: matrix 1048576, FFT 5120
```

## Check

```python
check(np.abs(product - np.fft.fft(np.eye(n))).max() < 1e-12, 'factorisation (1)')
print('F8 is a product of sparse factors')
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
