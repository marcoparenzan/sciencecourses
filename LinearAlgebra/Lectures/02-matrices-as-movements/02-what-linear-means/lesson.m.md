# 2.2 What "linear" means: grids stay grids, the origin stays put

**Question.** Three rules move the plane: $f(x,y) = (2x - y,\; x + y)$, $g(x,y) = (x + 2,\; y)$ and $h(x,y) = (x,\; y + x^2/4)$. Which of them is a matrix?

**You need:** 2.1. **You get:** the test that tells which movements a matrix can describe.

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
function draw(move, name)
  t = linspace(-3, 3, 61);
  for k = -3:3
    [x, y] = move(k + 0 * t, t);
    plot(x, y, 'Color', '#8c8c8c', 'LineWidth', 0.8); hold on
    [x, y] = move(t, k + 0 * t);
    plot(x, y, 'Color', '#8c8c8c', 'LineWidth', 0.8);
  end
  [ox, oy] = move(0, 0);
  plot(ox, oy, 'o', 'Color', '#000000', 'MarkerSize', 8)
  axis equal, xlim([-6 6]), ylim([-6 6]), title(name)
end
function [a, b] = move_f(x, y), a = 2 * x - y; b = x + y; end
function [a, b] = move_g(x, y), a = x + 2; b = y; end
function [a, b] = move_h(x, y), a = x; b = y + x .* x / 4; end

figure('Position', [100 100 1200 400])
subplot(1, 3, 1), draw(@move_f, 'f')
subplot(1, 3, 2), draw(@move_g, 'g')
subplot(1, 3, 3), draw(@move_h, 'h')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The black dot is where the origin lands. Under $f$ the lines stay straight and evenly spaced and the origin stays. Under $g$ the origin moves. Under $h$ lines bend.

## Equations

A movement $T$ is **linear** when it keeps the two operations of 1.2:

$$T(u + v) = T(u) + T(v) \tag{1}$$
$$T(t\,v) = t\,T(v) \tag{2}$$

Taking $t = 0$ in (2) gives $T(0) = 0$: **the origin cannot move**. Every linear movement of the plane is a matrix, because (1) and (2) give $T(x e_1 + y e_2) = x\,T(e_1) + y\,T(e_2)$.

## Compute

Test (1) and (2) on two arrows:

```matlab
function w = f(v), w = [2 * v(1) - v(2); v(1) + v(2)]; end
function w = g(v), w = [v(1) + 2; v(2)]; end
function w = h(v), w = [v(1); v(2) + v(1) * v(1) / 4]; end

function yes = is_linear(T)
  u = [1; 2]; v = [-3; 1];
  yes = norm(T(u + v) - (T(u) + T(v))) < 1e-12 && norm(T(3 * u) - 3 * T(u)) < 1e-12;
end

words = {'False', 'True'};
fprintf('f: %s, g: %s, h: %s\n', words{is_linear(@f) + 1}, words{is_linear(@g) + 1}, words{is_linear(@h) + 1})
```

```text
f: True, g: False, h: False
```

## Check

For $f$, the matrix made of the images of the basis arrows gives the same results everywhere:

```matlab
A = [f([1; 0]) f([0; 1])];
fprintf('%s\n', showm(A))
rng(3)
for i = 1:100
  v = randn(2, 1);
  check(norm(f(v) - A * v) < 1e-12, 'f is A')
end
check(is_linear(@f) && ~is_linear(@g) && ~is_linear(@h), 'only f')
```

```text
[ 2  -1 ]
[ 1   1 ]
```

### Answer

Only $f$, with matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$.

## Limits

A test on two arrows can show that a rule is **not** linear; it cannot prove that it is. The proof is the algebra of (1) and (2) for all vectors. The word "linear" is stricter than in school: the line $y = x + 2$ is not a linear function here.

## Exercises

1. Is $T(x,y) = (y, x)$ linear?
2. Is $T(x,y) = (xy, 0)$?

### Solutions

1. Yes: it is the matrix $\begin{bmatrix}0&1\\1&0\end{bmatrix}$.
2. No: $T(2,2) = (4, 0)$, not $2\,T(1,1) = (2, 0)$.

## Summary

- Linear: sums and multiples are preserved.
- The origin stays, grid lines stay straight, parallel and evenly spaced.
- Exactly the linear movements are matrices.
