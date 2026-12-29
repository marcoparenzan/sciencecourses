# 12.5 A complex number is a 2×2 matrix

**Question.** Which matrix is $2+i$, and what is its determinant?

**You need:** 12.3, 11.1. **You get:** complex arithmetic inside matrix arithmetic.

## The picture

The columns are where $1$ and $i$ go.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
end

% A matrix, one row per line, with the columns aligned.
function s = showm(A, digits)
  if nargin < 2, digits = 4; end
  if size(A, 2) == 0, s = '[no columns]'; return, end
  width = zeros(1, size(A, 2));
  for i = 1:size(A, 1)
    for j = 1:size(A, 2), width(j) = max(width(j), length(num(A(i, j), digits))); end
  end
  s = '';
  for i = 1:size(A, 1)
    if i > 1, s = [s sprintf('\n')]; end
    s = [s '['];
    for j = 1:size(A, 2)
      t = num(A(i, j), digits);
      s = [s ' ' repmat(' ', 1, width(j) - length(t) + (j > 1)) t];
    end
    s = [s ' ]'];
  end
end

% The square grid of side 1, after the 2 by 2 matrix A has moved it.
function transformed_grid(A, extent, color, width)
  if nargin < 2, extent = 3; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 0.8; end
  for k = -extent:extent
    p = A * [k k; -extent extent];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width); hold on
    p = A * [-extent extent; k k];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width);
  end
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
M = @(z) [real(z) -imag(z); imag(z) real(z)];
a = 2 + 1i;
Ma = M(a);
figure('Position', [100 100 600 600])
transformed_grid(Ma, 3)
arrow(Ma(:, 1), '#2a78d6', '1 goes to 2+i'), arrow(Ma(:, 2), '#eb6834', 'i goes to -1+2i')
axis equal, xlim([-4 4]), ylim([-4 4]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$M(a+bi) = \begin{bmatrix}a&-b\\b&a\end{bmatrix} = aI + bJ \tag{1}$$

Sum and product agree with those of numbers:

$$M(z+w) = M(z) + M(w), \qquad M(zw) = M(z)M(w) \tag{2}$$

Also $\det M(z) = |z|^2$ and $M(\bar z) = M(z)^\mathsf{T}$.

## Compute

```matlab
b = 1 - 3i;
fprintf('M(a) =\n%s\n', showm(M(a)))
fprintf('M(a) M(b) =\n%s\n', showm(M(a) * M(b)))
fprintf('a b = %s, det M(a) = %s\n', cx(a * b), num(det(M(a))))
```

```text
M(a) =
[ 2  -1 ]
[ 1   2 ]
M(a) M(b) =
[  5  5 ]
[ -5  5 ]
a b = 5-5i, det M(a) = 5
```

## Check

```matlab
D = M(a) * M(b) - M(a * b);
check(max(abs(D(:))) < 1e-12, 'product')
check(abs(det(M(a)) - 5) < 1e-12, 'determinant is |a|^2')
check(isequal(M(a)', M(conj(a))), 'transpose is conjugate')
disp('the matrices behave as the numbers')
```

```text
the matrices behave as the numbers
```

### Answer

$\begin{bmatrix}2&-1\\1&2\end{bmatrix}$, with determinant $5 = |2+i|^2$.

## Limits

Only matrices of the shape (1) are numbers. A general $2\times2$ matrix also shears and mirrors.

## Exercises

1. $M(i)$?
2. Why do $M(z)$ and $M(w)$ commute?

### Solutions

1. $J$.
2. Because $zw = wz$.

## Summary

- Complex numbers are the turn-and-stretch matrices.
- Determinant is squared modulus; transpose is conjugate.
