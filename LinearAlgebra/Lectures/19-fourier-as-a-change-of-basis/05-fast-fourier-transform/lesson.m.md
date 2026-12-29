# 19.5 The fast Fourier transform as a factorisation

**Question.** How can a $1024\times1024$ multiplication cost only a few thousand operations?

**You need:** 19.4, 5.6. **You get:** the FFT as a product of sparse matrices.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
sizes = 2 .^ (1:16);
figure('Position', [100 100 700 450])
loglog(sizes, sizes .* sizes, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'matrix: n²'), hold on
loglog(sizes, sizes / 2 .* log2(sizes), 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'FFT: (n/2) log2 n')
xlabel('n'), ylabel('multiplications'), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Sort the samples into even and odd. With $D = \mathrm{diag}(1, \omega, \omega^2, \dots)$, $\omega = e^{-2\pi i/n}$:

$$F_n = \begin{bmatrix}I & D\\ I & -D\end{bmatrix}\begin{bmatrix}F_{n/2} & 0\\ 0 & F_{n/2}\end{bmatrix} P_{\text{even, odd}} \tag{1}$$

Repeat on each half.

## Compute

```matlab
n = 8; h = 4;
B = zeros(n, n); Fh = zeros(n, n); P = zeros(n, n);
small = fft(eye(h));
for i = 1:h
  w = exp(-2i * pi * (i - 1) / n);
  B(i, i) = 1; B(i, i + h) = w; B(i + h, i) = 1; B(i + h, i + h) = -w;
  Fh(i, 1:h) = small(i, :); Fh(i + h, h + 1:n) = small(i, :);
  P(i, 2 * i - 1) = 1; P(i + h, 2 * i) = 1;
end
product = B * Fh * P;
fprintf('n = 1024: matrix %d, FFT %d\n', 1024 * 1024, 512 * 10)
```

```text
n = 1024: matrix 1048576, FFT 5120
```

## Check

```matlab
check(max(max(abs(product - fft(eye(n))))) < 1e-12, 'factorisation (1)')
disp('F8 is a product of sparse factors')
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
