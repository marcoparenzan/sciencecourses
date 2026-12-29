# 7.1 The column space: what can be reached

**Question.** For $A = \begin{bmatrix}1&0&1\\0&1&1\\1&1&2\end{bmatrix}$, which of $(1,2,3)$ and $(1,2,4)$ can be written as $Ax$?

**You need:** 6.3. **You get:** the first of the four subspaces.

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
figure('Position', [100 100 700 600])
space(3.5, 30, -70)
planes([1 1 -1 0], {'#8c8c8c'}, 3.5, 0.35)
arrow3(A(:, 1), '#2a78d6'), arrow3(A(:, 2), '#eb6834'), arrow3(A(:, 3), '#1b9e5a')
arrow3([1 2 3], '#000000', '(1, 2, 3)')
arrow3([1 2 4], '#8e44ad', '(1, 2, 4)')
legend('Location', 'northwest'), title('the column space is a plane')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **column space** $C(A)$ is the span of the columns: all the vectors $Ax$. For an $m \times n$ matrix it lives in $\mathbb{R}^m$, and

$$Ax = b \text{ has a solution} \iff b \in C(A) \tag{1}$$

Here the third column is the sum of the first two, so $C(A)$ is the plane $b_3 = b_1 + b_2$.

## Compute

```matlab
function s = yes_no(value)
  if value, s = 'True'; else, s = 'False'; end
end
function result = reachable(A, b)
  result = rank([A b]) == rank(A);
end

fprintf('rank %d\n', rank(A))
fprintf('an orthonormal basis of C(A):\n%s\n', showm(gram_basis(A)))
fprintf('(1,2,3): %s, (1,2,4): %s\n', yes_no(reachable(A, [1; 2; 3])), yes_no(reachable(A, [1; 2; 4])))
```

```text
rank 2
an orthonormal basis of C(A):
[ 0.7071  -0.4082 ]
[      0   0.8165 ]
[ 0.7071   0.4082 ]
(1,2,3): True, (1,2,4): False
```

## Check

```matlab
fprintf('A (1, 2, 0) = %s\n', show(A * [1; 2; 0], 0))
check(reachable(A, [1; 2; 3]) && ~reachable(A, [1; 2; 4]), 'membership')
check(isequal(A * [1; 2; 0], [1; 2; 3]), 'one solution')
```

```text
A (1, 2, 0) = [1 2 3]
```

### Answer

Only $(1,2,3)$, for example as $A(1,2,0)$.

## Limits

Row operations change the column space. Use them to find **which** columns have pivots, then take those columns of the original matrix.

## Exercises

1. What is $C(I)$?
2. What is the column space of the zero matrix?

### Solutions

1. All of $\mathbb{R}^n$.
2. $\{0\}$.

## Summary

- $C(A)$: everything $A$ can produce.
- It decides whether $Ax = b$ is solvable.
