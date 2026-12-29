# 9.1 Right angles between vectors and between subspaces

**Question.** Are the floor and a wall of a room orthogonal subspaces?

**You need:** 1.5, 6.2. **You get:** what it means for whole spaces to be perpendicular.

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
figure('Position', [100 100 700 600])
space(2, 25, -50)
planes([0 0 1 0; 1 0 0 0], {'#2a78d6', '#eb6834'}, 2)
arrow3([0 1.5 0], '#000000', 'in both')
legend('Location', 'northwest'), title('floor and wall share a line')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Two vectors are **orthogonal** when $u \cdot v = 0$. Two subspaces $S$ and $T$ are orthogonal when

$$s \cdot t = 0 \quad \text{for every } s \in S,\ t \in T \tag{1}$$

A vector in both would have $s \cdot s = 0$, so **orthogonal subspaces meet only in 0**. It is enough to test (1) on the basis vectors.

## Compute

```matlab
floor_basis = [1 0; 0 1; 0 0];
wall_basis = [0 0; 1 0; 0 1];
fprintf('dot products of the basis vectors:\n%s\n', showm(floor_basis' * wall_basis))
fprintf('(1,2,2).(2,1,-2) = %d\n', dot([1 2 2], [2 1 -2]))
```

```text
dot products of the basis vectors:
[ 0  0 ]
[ 1  0 ]
(1,2,2).(2,1,-2) = 0
```

## Check

```matlab
P = floor_basis' * wall_basis;
check(dot([0 1 0], [0 1 0]) ~= 0 && any(P(:) ~= 0), 'not orthogonal')
disp('floor and wall are not orthogonal subspaces')
```

```text
floor and wall are not orthogonal subspaces
```

### Answer

No. They meet at right angles as surfaces, but share a line, and a vector of that line is not orthogonal to itself.

## Limits

Orthogonal subspaces of space have dimensions adding to at most 3: a plane and a line can be, two planes cannot.

## Exercises

1. Which line is orthogonal to the floor?
2. Is $\{0\}$ orthogonal to every subspace?

### Solutions

1. The $z$ axis.
2. Yes.

## Summary

- Orthogonal subspaces: every vector of one is at right angles to every vector of the other.
- They intersect only in 0.
