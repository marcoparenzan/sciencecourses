# 3.6 The inverse: undoing a movement

**Question.** The matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$ has moved the plane. Which matrix puts every point back?

**You need:** 3.5. **You get:** the inverse as the movement run backwards.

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
```

```matlab
A = [2 -1; 1 1];
Ai = inv(A);

function panel(k, M, name)
  subplot(1, 3, k)
  transformed_grid(M, 2)
  arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834')
  axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title(name)
end

figure('Position', [100 100 1200 400])
panel(1, eye(2), 'start')
panel(2, A, 'after A')
panel(3, Ai * A, 'after A, then the inverse')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$A^{-1}$ is the matrix with

$$A^{-1}A = I, \qquad AA^{-1} = I \tag{1}$$

For a $2\times 2$ matrix, when $ad - bc \neq 0$:

$$\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix} \tag{2}$$

To undo two movements, undo the last one first:

$$(AB)^{-1} = B^{-1}A^{-1} \tag{3}$$

## Compute

```matlab
fprintf('A^-1 =\n%s\n', showm(Ai))
fprintf('ad - bc = %s\n', num(det(A)))
B = [1 1; 0 1];
fprintf('(AB)^-1 =\n%s\n', showm(inv(A * B)))
fprintf('B^-1 A^-1 =\n%s\n', showm(inv(B) * Ai))
```

```text
A^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
ad - bc = 3
(AB)^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
B^-1 A^-1 =
[  0.6667  -0.3333 ]
[ -0.3333   0.6667 ]
```

## Check

```matlab
left = Ai * A; right = A * Ai;
fprintf('%s\n', showm(left))
check(max(abs(left(:) - right(:))) < 1e-12, 'both sides')
difference = inv(A * B) - inv(B) * Ai;
check(max(abs(difference(:))) < 1e-12, 'reverse order')
```

```text
[ 1  0 ]
[ 0  1 ]
```

### Answer

$A^{-1} = \tfrac13\begin{bmatrix}1&1\\-1&2\end{bmatrix}$.

## Limits

Only square matrices can have an inverse on both sides, and not all of them do (3.7). To solve a system do not compute the inverse: eliminate (5.3). It is cheaper and more accurate.

## Exercises

1. What is the inverse of a rotation by $\theta$?
2. And of a mirror?

### Solutions

1. The rotation by $-\theta$.
2. The mirror itself.

## Summary

- The inverse runs the movement backwards.
- Undoing a sequence goes in reverse order.
