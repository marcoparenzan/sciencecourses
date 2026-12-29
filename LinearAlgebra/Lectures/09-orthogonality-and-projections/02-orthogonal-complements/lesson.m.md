# 9.2 Orthogonal complements

**Question.** Split $(3,0,3)$ into a part along $(1,2,2)$ and a part at right angles to it.

**You need:** 9.1, 7.2. **You get:** the split of a space into two perpendicular parts.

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
```

```matlab
a = [1; 2; 2]; v = [3; 0; 3];
along = dot(v, a) / dot(a, a) * a;
rest = v - along;
figure('Position', [100 100 700 600])
space(3, 22, -10)
planes([1 2 2 0], {'#8c8c8c'}, 3, 0.3)
arrow3(v, '#000000', 'v'), arrow3(along, '#2a78d6', 'along a'), arrow3(rest, '#eb6834', 'in the plane')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The **orthogonal complement** $S^\perp$ holds all vectors at right angles to $S$. In $\mathbb{R}^n$:

$$\dim S + \dim S^\perp = n, \qquad (S^\perp)^\perp = S \tag{1}$$

and every $v$ splits in exactly one way as $v = s + t$ with $s \in S$, $t \in S^\perp$. The complement of the span of the columns of $A$ is $N(A^\mathsf{T})$.

## Compute

```matlab
complement = special_solutions([1 2 2]);
fprintf('basis of the complement:\n%s\n', showm(complement))
fprintf('along = %s, rest = %s\n', show(along, 2), show(rest, 2))
```

```text
basis of the complement:
[ -2  -2 ]
[  1   0 ]
[  0   1 ]
along = [1 2 2], rest = [2 -2 1]
```

## Check

```matlab
fprintf('a.rest = %s\n', num(dot(a, rest), 2))
check(abs(dot(a, rest)) < 1e-12 && size(complement, 2) == 2, 'complement')
check(norm(along - [1; 2; 2]) < 1e-12 && norm(rest - [2; -2; 1]) < 1e-12, 'the two parts')
```

```text
a.rest = 0
```

### Answer

$(3,0,3) = (1,2,2) + (2,-2,1)$.

## Limits

A complement is not the set-theoretic "everything else": $S^\perp$ is a subspace, and most vectors are in neither.

## Exercises

1. What is the complement of the whole space?
2. Of the plane $x = 0$?

### Solutions

1. $\{0\}$.
2. The $x$ axis.

## Summary

- $S \oplus S^\perp$ is the whole space.
- Dimensions add up.
