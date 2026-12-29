# 19.3 The roots of unity as a basis

**Question.** Are the sampled waves $e^{2\pi ijk/8}$ orthogonal?

**You need:** 12.6, 18.1. **You get:** the finite Fourier basis.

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

% A complex matrix, one row per line, with the columns aligned.
function s = showmc(A, digits)
  if nargin < 2, digits = 4; end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(cx(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = cx(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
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
wave = @(f, n) exp(2i * pi * f * (0:n - 1)' / n);
k8 = 0:7;
figure('Position', [100 100 900 600])
frequencies = [0 1 2 4];
for row = 1:4
  f = frequencies(row);
  subplot(4, 1, row)
  stems(k8, real(wave(f, 8)), '#2a78d6'), ylim([-1.3 1.3]), title(sprintf('frequency %d, real part', f))
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$w_f[k] = e^{2\pi i fk/n}, \qquad \langle w_f, w_g\rangle = n\,\delta_{fg} \tag{1}$$

because a sum of all the $n$-th roots of unity, other than all ones, is zero. So $w_f/\sqrt n$ is an orthonormal basis of $\mathbb{C}^n$.

## Compute

```matlab
G = zeros(8, 8);
for f = 0:7
  for g = 0:7
    G(f + 1, g + 1) = wave(f, 8)' * wave(g, 8);
  end
end
fprintf('%s\n', showmc(G, 0))
```

```text
[ 8  0  0  0  0  0  0  0 ]
[ 0  8  0  0  0  0  0  0 ]
[ 0  0  8  0  0  0  0  0 ]
[ 0  0  0  8  0  0  0  0 ]
[ 0  0  0  0  8  0  0  0 ]
[ 0  0  0  0  0  8  0  0 ]
[ 0  0  0  0  0  0  8  0 ]
[ 0  0  0  0  0  0  0  8 ]
```

## Check

```matlab
check(max(max(abs(G - 8 * eye(8)))) < 1e-9, 'orthogonal')
disp('eight perpendicular waves')
```

```text
eight perpendicular waves
```

### Answer

Yes: their Gram matrix is $8I$.

## Limits

Frequencies $f$ and $f + n$ give the same samples: aliasing.

## Exercises

1. Which frequency is $(1,-1,1,-1,\dots)$?
2. Conjugate of $w_1$ for $n = 8$?

### Solutions

1. $n/2$.
2. $w_7$.

## Summary

- $n$ samples, $n$ orthogonal waves.
