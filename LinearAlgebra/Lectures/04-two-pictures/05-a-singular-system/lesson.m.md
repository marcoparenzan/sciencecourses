# 4.5 A singular system seen both ways

**Question.** Three planes, no two parallel, and yet no common point. How?

**You need:** 4.3, 4.4. **You get:** what singular looks like by rows and by columns.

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
A = [1 1 0; 0 1 1; 1 2 1];
three = [1 1 0 1; 0 1 1 1; 1 2 1 -1];
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};

figure('Position', [100 100 1200 550])
subplot(1, 2, 1)
space(3, 25, 20)
planes(three, colours, 3)
title('three planes')
subplot(1, 2, 2)
space(3, 35.3, -45)      % looking along (1, -1, 1), the direction of the three lines
planes(three, colours, 3, 1)
title('seen along the prism: a triangle')
```

![Figure 1](lesson.m_images/cell-003-1.png)

```matlab
figure('Position', [100 100 700 600])
space(2.5, 20, -60)
planes([1 1 -1 0], {'#8c8c8c'}, 2.5, 0.3)
arrow3(A(:, 1), '#2a78d6', 'column 1')
arrow3(A(:, 2), '#eb6834', 'column 2')
arrow3(A(:, 3), '#1b9e5a', 'column 3')
arrow3([1 1 -1], '#000000', 'b, off the plane')
legend('Location', 'northwest'), title('the three columns lie in one plane')
```

![Figure 2](lesson.m_images/cell-004-1.png)

The planes cut each other in pairs along three parallel lines. The columns lie in one plane, so their combinations never leave it.

## Equations

Row 3 of $A$ is row 1 plus row 2. So the left sides satisfy the same relation, and a solution can exist only if the right sides do:

$$b_3 = b_1 + b_2 \tag{1}$$

By columns: $a_2 = a_1 + a_3$, and all three columns lie on the plane $z = x + y$. So $b$ is reachable only if $b_3 = b_1 + b_2$, the same condition (1).

## Compute

```matlab
fprintf('rank %d, det %s\n', rank(A), num(det(A)))
for b = [1 1; 1 1; -1 2]
  [R, pivots] = rref([A b]);
  if any(pivots == 4), verdict = 'no solution'; else, verdict = 'infinitely many'; end
  fprintf('b = %s:\n%s\n%s\n', show(b), showm(R), verdict)
end
```

```text
rank 2, det 0
b = [1.0000 1.0000 -1.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  0 ]
[ 0  0   0  1 ]
no solution
b = [1.0000 1.0000 2.0000]:
[ 1  0  -1  0 ]
[ 0  1   1  1 ]
[ 0  0   0  0 ]
infinitely many
```

## Check

```matlab
N = special_solutions(A);
n = N(:, 1);
fprintf('A n = 0 for n = %s\n', show(n))
check(norm(A * n) < 1e-12, 'null direction')
check(isequal(A(:, 2), A(:, 1) + A(:, 3)), 'a2 = a1 + a3')
```

```text
A n = 0 for n = [1.0000 -1.0000 1.0000]
```

### Answer

One equation's left side is a combination of the others while its right side is not. The planes form a prism.

## Limits

Whether the columns satisfy $z = x + y$ is a property of this matrix. In general the plane of the columns is found as in 7.1.

## Exercises

1. For which $c$ does $b = (2, 3, c)$ have solutions?
2. When it has, how many?

### Solutions

1. $c = 5$.
2. Infinitely many: a line.

## Summary

- Singular by rows: the planes have no single common point.
- Singular by columns: the arrows do not fill space.
- The same condition on $b$ shows in both.
