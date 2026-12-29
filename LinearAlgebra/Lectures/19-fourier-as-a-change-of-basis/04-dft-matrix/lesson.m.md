# 19.4 The discrete Fourier transform matrix

**Question.** Which frequencies are in a signal of 16 samples?

**You need:** 19.3, 8.4. **You get:** the transform as a change of basis.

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

% A vertical line with a dot on top for each sample.
function stems(x, y, color)
  for k = 1:numel(x)
    plot([x(k) x(k)], [0 y(k)], 'Color', color), hold on
  end
  plot(x, y, 'o', 'Color', color)
end
```

```matlab
n = 16;
t = (0:n - 1)';
x = cos(2 * pi * 2 * t / n) + 0.5 * sin(2 * pi * 5 * t / n);
F = fft(eye(n));
X = F * x;
figure('Position', [100 100 900 550])
subplot(2, 1, 1), stems(t, x, '#2a78d6'), title('samples: standard basis')
subplot(2, 1, 2), stems(t, abs(X), '#eb6834'), title('|coordinates| in the Fourier basis')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$X = Fx, \qquad F_{jk} = e^{-2\pi ijk/n}, \qquad F^\dagger F = nI \tag{1}$$

so $x = \frac1n F^\dagger X$. Up to $\sqrt n$, $F$ is unitary: the energy is kept,

$$\sum|x_k|^2 = \frac1n\sum|X_j|^2 \tag{2}$$

## Compute

```matlab
for j = 0:n - 1
  if abs(X(j + 1)) > 1e-9
    fprintf('frequency %d: %s\n', j, cx(X(j + 1), 2))
  end
end
```

```text
frequency 2: 8
frequency 5: -4i
frequency 11: 4i
frequency 14: 8
```

## Check

```matlab
check(isequal(find(abs(X) > 1e-9)' - 1, [2 5 11 14]), 'frequencies')
check(norm(X - fft(x)) < 1e-9, 'same as the library transform')
check(abs(sum(x .* x) - norm(X) ^ 2 / n) < 1e-9, 'energy')
disp('2 and 5, with their mirrors')
```

```text
2 and 5, with their mirrors
```

### Answer

Frequencies 2 and 5 (and their mirrors 14 and 11).

## Limits

A frequency that does not fit a whole number of periods leaks into all coefficients.

## Exercises

1. $X_0$ is what?
2. For a real signal, $X_{n-j}$?

### Solutions

1. The sum of the samples.
2. $\overline{X_j}$.

## Summary

- The DFT is one matrix: coordinates in the basis of waves.
