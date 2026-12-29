# 7.6 Row space and left null space

**Question.** Which combination of the **rows** of $\begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$ gives zero?

**You need:** 7.2, 3.8. **You get:** the third and fourth subspaces.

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

function arrow3(v, color, label)
  if nargin < 3, label = ''; end
  quiver3(0, 0, 0, v(1), v(2), v(3), 0, 'Color', color, 'LineWidth', 2, 'DisplayName', label);
  hold on
end

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
end

% The planes a x + b y + c z = d (one per row), as far as they are inside the box.
function planes(rows, colors, radius, alpha)
  if nargin < 4, alpha = 0.45; end
  half = [radius * 4 / 3, radius * 4 / 3, radius];
  for n = 1:size(rows, 1)
    p = rows(n, :);
    [~, k] = max(abs(p(1:3)));                 % solve for this variable, mesh the other two
    i = mod(k, 3) + 1; j = mod(k + 1, 3) + 1;
    u = linspace(-half(i), half(i), 49); v = linspace(-half(j), half(j), 49);
    for r = 1:48
      for s = 1:48
        corners = zeros(4, 3);
        corners(:, i) = [u(r); u(r+1); u(r+1); u(r)];
        corners(:, j) = [v(s); v(s); v(s+1); v(s+1)];
        corners(:, k) = (p(4) - p(i) * corners(:, i) - p(j) * corners(:, j)) / p(k);
        corners = clip(corners, k, 1, half(k));      % cut away what is outside the box
        corners = clip(corners, k, -1, half(k));
        if size(corners, 1) > 2
          fill3(corners(:, 1)', corners(:, 2)', corners(:, 3)', colors{n}, 'FaceAlpha', alpha); hold on
        end
      end
    end
  end
end

% The part of a polygon in space (one corner per row) where direction * p(axis) <= limit.
function out = clip(polygon, axis_number, direction, limit)
  out = zeros(0, 3);
  count = size(polygon, 1);
  for i = 1:count
    p = polygon(i, :); q = polygon(mod(i, count) + 1, :);
    a = direction * p(axis_number); b = direction * q(axis_number);
    if a <= limit, out = [out; p]; end
    if (a <= limit) ~= (b <= limit)
      t = (limit - a) / (b - a);
      out = [out; p + t * (q - p)];
    end
  end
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

% An orthonormal basis of the column space: Gram-Schmidt, applied twice, on the pivot columns.
function Q = gram_basis(A)
  [~, pivots] = rref(A);
  Q = [];
  for j = pivots
    v = A(:, j);
    for again = 1:2
      for k = 1:size(Q, 2), v = v - (Q(:, k)' * v) * Q(:, k); end
    end
    Q = [Q v / norm(v)];
  end
end
```

```matlab
A = [1 0 1; 0 1 1; 1 1 2];
Y = special_solutions(A'); y = Y(:, 1);
N = special_solutions(A);
figure('Position', [100 100 1200 500])
subplot(1, 2, 1), space(2.2, 30, -70)
planes([1 1 -1 0], {'#8c8c8c'}, 2.2, 0.3)
for i = 1:3, arrow3(A(i, :), '#2a78d6'), end
arrow3(N(:, 1), '#000000')
title('input side: rows, and the null space')
subplot(1, 2, 2), space(2.2, 30, -70)
planes([1 1 -1 0], {'#8c8c8c'}, 2.2, 0.3)
for j = 1:3, arrow3(A(:, j), '#eb6834'), end
arrow3(y, '#000000')
title('output side: columns, and the left null space')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

| Subspace | Definition | Lives in | Dimension |
|---|---|---|---|
| column space | $C(A)$ | $\mathbb{R}^m$ | $r$ |
| null space | $N(A)$ | $\mathbb{R}^n$ | $n - r$ |
| row space | $C(A^\mathsf{T})$ | $\mathbb{R}^n$ | $r$ |
| left null space | $N(A^\mathsf{T})$ | $\mathbb{R}^m$ | $m - r$ |

"Left" because $y^\mathsf{T}A = 0$. Each $y$ is a recipe of rows that cancels, and a condition on $b$: $y \cdot b = 0$.

## Compute

```matlab
fprintf('y = %s\n', show(y, 2))
fprintf('basis of the row space:\n%s\n', showm(gram_basis(A')))
```

```text
y = [-1 -1 1]
basis of the row space:
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
```

## Check

```matlab
fprintf('y^T A = %s\n', show(A' * y, 2))
check(norm(A' * y) < 1e-12, 'left null')
check(isequal(y, [-1; -1; 1]), 'row3 - row1 - row2')
fprintf('y.(1,2,3) = %s, y.(1,2,4) = %s\n', num(dot(y, [1; 2; 3])), num(dot(y, [1; 2; 4])))
```

```text
y^T A = [0 0 0]
y.(1,2,3) = 0, y.(1,2,4) = 1
```

### Answer

Row 3 minus row 1 minus row 2.

## Limits

This matrix is symmetric, so the two sides look alike. For an $m \times n$ matrix they are spaces of different sizes.

## Exercises

1. For a 3×4 matrix of rank 2, give the four dimensions.
2. What does $y\cdot b = 0$ mean for $Ax = b$?

### Solutions

1. $C$: 2, $N$: 2, row space: 2, left null: 1.
2. It is a condition for a solution to exist.

## Summary

- Four subspaces, two on each side.
- The left null space holds the conditions on $b$.
