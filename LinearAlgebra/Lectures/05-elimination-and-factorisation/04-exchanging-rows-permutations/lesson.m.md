# 5.4 Exchanging rows: permutations

**Question.** The system $2y + z = 7$, $x + y = 3$, $2x + z = 5$ starts with a zero where the pivot should be. Is it unsolvable?

**You need:** 5.3. **You get:** permutation matrices.

## The picture

Exchanging two components is a mirror of space:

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
```

```matlab
v = [3 1 0];
figure('Position', [100 100 700 600])
space(3, 25, -60)
planes([1 -1 0 0], {'#8c8c8c'}, 3, 0.3)
arrow3(v, '#2a78d6', 'v')
arrow3([v(2) v(1) v(3)], '#eb6834', 'first two exchanged')
legend('Location', 'northwest'), title('the mirror x = y')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A **permutation matrix** $P$ is the identity with its rows reordered. $PA$ reorders the rows of $A$ in the same way:

$$P_{12} = \begin{bmatrix}0&1&0\\1&0&0\\0&0&1\end{bmatrix} \tag{1}$$

There are $n!$ permutations of $n$ rows, and $P^{-1} = P^\mathsf{T}$.

## Compute

```matlab
A = [0 2 1; 1 1 0; 2 0 1];
b = [7; 3; 5];
P = [0 1 0; 1 0 0; 0 0 1];
fprintf('P A =\n%s\n', showm(P * A))
fprintf('P b = %s\n', show(P * b, 0))
x = (P * A) \ (P * b);
fprintf('x = %s\n', show(x, 4))
```

```text
P A =
[ 1  1  0 ]
[ 0  2  1 ]
[ 2  0  1 ]
P b = [3 7 5]
x = [1 2 3]
```

## Check

```matlab
fprintf('%s\n', showm(P' * P))
check(norm(x - [1; 2; 3]) < 1e-12, '(1, 2, 3)')
check(norm(A * x - b) < 1e-12, 'the original system too')
```

```text
[ 1  0  0 ]
[ 0  1  0 ]
[ 0  0  1 ]
```

### Answer

No: put another equation first. The solution is $(1, 2, 3)$.

## Limits

If the whole column below is zero too, no exchange helps: the matrix is singular. Computers exchange rows even when the pivot is not zero, to take the largest one (20.3).

## Exercises

1. What does $AP$ do?
2. How many permutation matrices are 3×3?

### Solutions

1. It reorders the columns.
2. Six.

## Summary

- A zero pivot is cured by exchanging rows.
- Exchanges are permutation matrices, orthogonal ones.
