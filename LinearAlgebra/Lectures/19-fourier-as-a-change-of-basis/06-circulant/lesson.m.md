# 19.6 Circulant matrices and convolution

**Question.** What are the eigenvectors of a matrix that averages each sample with its neighbours, round a circle?

**You need:** 19.4, 13.1. **You get:** one basis for all shift-invariant maps.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end

% A number with at most this many decimals.
function s = num(x, digits)
  if nargin < 2, digits = 4; end
  s = sprintf('%.*f', digits, x + 0);
  if any(s == '.'), s = regexprep(s, '\.?0+$', ''); end
  if strcmp(s, '-0'), s = '0'; end
end

% A complex number as a+bi, or a list of them, with at most this many decimals.
function s = cx(z, digits)
  if nargin < 2, digits = 4; end
  if numel(z) > 1
    s = '[';
    for k = 1:numel(z)
      if k > 1, s = [s '  ']; end
      s = [s cx(z(k), digits)];
    end
    s = [s ']'];
    return
  end
  re = num(real(z), digits); im = num(imag(z), digits);
  if strcmp(im, '0'), s = re; return, end
  if strcmp(im, '1'), unit = 'i'; elseif strcmp(im, '-1'), unit = '-i'; else, unit = [im 'i']; end
  if strcmp(re, '0'), s = unit; elseif unit(1) == '-', s = [re unit]; else, s = [re '+' unit]; end
end
```

```matlab
n = 32;
C = zeros(n, n);
for i = 0:n - 1
  C(i + 1, i + 1) = 0.5;
  C(i + 1, mod(i + 1, n) + 1) = 0.25;
  C(i + 1, mod(i + n - 1, n) + 1) = 0.25;
end
k = (0:n - 1)';
wave = cos(2 * pi * 3 * k / n);
figure('Position', [100 100 800 400])
plot(k, wave, 'o-', 'Color', '#2a78d6', 'DisplayName', 'a wave'), hold on
plot(k, C * wave, 'o-', 'Color', '#eb6834', 'DisplayName', 'averaged: same shape, smaller')
legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A **circulant** matrix applies the same weights at every position: $Cx = c \circledast x$. Every circulant has the Fourier waves as eigenvectors, with

$$\lambda = Fc \tag{1}$$

so convolution becomes multiplication: $F(c \circledast x) = (Fc)\odot(Fx)$.

## Compute

```matlab
c = C(:, 1);
lambda = fft(c);
fprintf('eigenvalues at frequencies 0, 3, 16: %s, %s, %s\n', cx(lambda(1)), cx(lambda(4)), cx(lambda(17)))
```

```text
eigenvalues at frequencies 0, 3, 16: 1, 0.9157, 0
```

## Check

```matlab
rng(7)
x = randn(n, 1);
left = fft(C * x);
right = lambda .* fft(x);
check(max(abs(left - right)) < 1e-9, 'convolution theorem')
for f = 0:n - 1
  check(abs(lambda(f + 1) - (0.5 + 0.5 * cos(2 * pi * f / n))) < 1e-9, 'eigenvalue formula')
end
disp('waves are the eigenvectors')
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
