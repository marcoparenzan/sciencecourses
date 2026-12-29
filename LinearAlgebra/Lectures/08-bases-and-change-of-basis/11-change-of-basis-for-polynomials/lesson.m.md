# 8.11 Change of basis for polynomials

**Question.** Write $p(x) = 2 - 3x + x^2$ in powers of $(x - 1)$.

**You need:** 6.7 for the idea that polynomials are vectors, 8.2. **You get:** change of basis where the vectors are not arrows.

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

function s = show(v, digits)
  s = '[';
  for k = 1:numel(v)
    if k > 1, s = [s ' ']; end
    if nargin < 2          % four decimals, or at most this many
      t = sprintf('%.4f', v(k) + 0);
      if strcmp(t, '-0.0000'), t = '0.0000'; end
    else
      t = num(v(k), digits);
    end
    s = [s t];
  end
  s = [s ']'];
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
```

```matlab
x = linspace(-0.5, 3, 200);
blue = '#2a78d6'; orange = '#eb6834'; green = '#1b9e5a';
figure('Position', [100 100 900 420])
subplot(1, 2, 1)
plot(x, ones(size(x)), 'Color', blue, 'DisplayName', '1'), hold on, plot(x, x, 'Color', orange, 'DisplayName', 'x'), plot(x, x.^2, 'Color', green, 'DisplayName', 'x^2')
grid on, legend('Location', 'northwest'), title('first basis')
subplot(1, 2, 2)
plot(x, ones(size(x)), 'Color', blue, 'DisplayName', '1'), hold on, plot(x, x - 1, 'Color', orange, 'DisplayName', 'x - 1'), plot(x, (x - 1).^2, 'Color', green, 'DisplayName', '(x - 1)^2')
grid on, legend('Location', 'northwest'), title('second basis')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The "arrows" of these bases are functions.

## Equations

The polynomials of degree at most 2 form a space of dimension 3. In the basis $1, x, x^2$ our $p$ has coordinates $(2, -3, 1)$. The columns of $P$ are the new basis written in the old one:

$$1 = (1,0,0), \quad x - 1 = (-1, 1, 0), \quad (x-1)^2 = (1, -2, 1) \tag{1}$$

The new coordinates are $P^{-1}(2,-3,1)$.

## Compute

```matlab
P = [1 -1 1; 0 1 -2; 0 0 1];
old = [2; -3; 1];
c = P \ old;
fprintf('P =\n%s\n', showm(P))
fprintf('coordinates in powers of (x - 1): %s\n', show(c, 2))
```

```text
P =
[ 1  -1   1 ]
[ 0   1  -2 ]
[ 0   0   1 ]
coordinates in powers of (x - 1): [0 -1 1]
```

## Check

The two expressions must agree at every $x$:

```matlab
first = old(1) + old(2) * x + old(3) * x.^2;
second = c(1) + c(2) * (x - 1) + c(3) * (x - 1).^2;
gap = max(abs(first - second));
parts = strsplit(sprintf('%.2E', gap), 'E');
fprintf('largest difference: %sE%+d\n', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}))
check(gap < 1e-12, 'same polynomial')
check(norm(c - [0; -1; 1]) < 1e-12, '(0, -1, 1)')
```

```text
largest difference: 1.33E-15
```

### Answer

$p(x) = -(x-1) + (x-1)^2$.

## Limits

The powers $1, x, x^2, \dots$ of high degree look alike on an interval: a poor basis for computing. Orthogonal polynomials are much better (10.9).

## Exercises

1. Why is the first coordinate zero?
2. What are the coordinates of $x^2$ in the second basis?

### Solutions

1. Because $p(1) = 0$.
2. $x^2 = 1 + 2(x-1) + (x-1)^2$: $(1, 2, 1)$.

## Summary

- Polynomials are vectors; a basis gives them coordinates.
- The same $P^{-1}$ rule changes them.
