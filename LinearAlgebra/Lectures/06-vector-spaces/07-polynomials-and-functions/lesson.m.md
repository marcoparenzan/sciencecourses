# 6.7 Spaces whose vectors are polynomials and functions

**Question.** Can taking a derivative be written as a matrix?

**You need:** 6.5, 2.1. **You get:** linear maps on functions.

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

% A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0.
function N = special_solutions(A)
  [R, pivots] = rref(A);
  free = [];
  for c = 1:size(A, 2)
    if ~any(pivots == c), free = [free c]; end
  end
  N = zeros(size(A, 2), numel(free));
  for k = 1:numel(free)
    N(free(k), k) = 1;
    for i = 1:numel(pivots), N(pivots(i), k) = -R(i, free(k)); end
  end
end
```

```matlab
x = linspace(-1.5, 1.5, 200);
figure
plot(x, 1 + 2 * x + 3 * x.^2 + 4 * x.^3, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'p'), hold on
plot(x, 2 + 6 * x + 12 * x.^2, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'p''')
grid on, xlim([-1.5 1.5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Polynomials of degree at most 3 add and scale: a space of dimension 4 with basis $1, x, x^2, x^3$. The derivative is linear:

$$(ap + bq)' = a p' + b q' \tag{1}$$

So it has a matrix, whose columns are the derivatives of the basis: $0, 1, 2x, 3x^2$.

$$D = \begin{bmatrix}0&1&0&0\\0&0&2&0\\0&0&0&3\\0&0&0&0\end{bmatrix} \tag{2}$$

## Compute

```matlab
D = [0 1 0 0; 0 0 2 0; 0 0 0 3; 0 0 0 0];
p = [1; 2; 3; 4];
dp = D * p;
fprintf('p'' = %s\n', show(dp, 0))
fprintf('null space (constants):\n%s\n', showm(special_solutions(D)))
fprintf('rank %d\n', rank(D))
```

```text
p' = [2 6 12 0]
null space (constants):
[ 1 ]
[ 0 ]
[ 0 ]
[ 0 ]
rank 3
```

## Check

Against a numerical slope, and the fourth derivative:

```matlab
P = @(t) p(1) + p(2) * t + p(3) * t^2 + p(4) * t^3;
slope = (P(0.7 + 1e-6) - P(0.7 - 1e-6)) / 2e-6;
exact = dp(1) + dp(2) * 0.7 + dp(3) * 0.49;
fprintf('slope %s, from D %s\n', num(slope), num(exact))
D4 = D * D * D * D;
check(abs(slope - exact) < 1e-5 && all(D4(:) == 0), 'D^4 = 0')
```

```text
slope 12.08, from D 12.08
```

### Answer

Yes. On cubics it is the matrix (2); it flattens the constants and has rank 3.

## Limits

On all functions the derivative is still linear but no finite matrix holds it. On a grid it becomes a large sparse one (24.8).

## Exercises

1. Why is $D^4 = 0$?
2. Is integration from 0 a map from cubics to cubics?

### Solutions

1. The fourth derivative of a cubic vanishes.
2. No: it can reach degree 4.

## Summary

- Functions can be vectors.
- A linear operation on them becomes a matrix once a basis is chosen.
