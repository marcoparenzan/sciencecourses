# 2.7 Maps between different dimensions

**Question.** A drawing program shows a 3D cube on a flat screen with the matrix $\begin{bmatrix}1&0&-0.5\\0&1&-0.5\end{bmatrix}$. Where on the screen is the corner $(2, 2, 2)$?

**You need:** 2.1. **You get:** matrices that are not square, and how to read their shape.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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
M = [1 0 -0.5; 0 1 -0.5];
blue = '#2a78d6'; orange = '#eb6834'; green = '#1b9e5a'; gray = '#8c8c8c'; black = '#000000';
corners = zeros(3, 8);
for i = 0:7
  corners(:, i + 1) = 2 * [mod(i, 2); mod(floor(i / 2), 2); mod(floor(i / 4), 2)];
end

figure
for i = 0:7
  for bit = [1 2 4]
    if mod(floor(i / bit), 2) == 0
      p = M * corners(:, i + 1); q = M * corners(:, i + bit + 1);
      plot([p(1) q(1)], [p(2) q(2)], 'Color', gray, 'LineWidth', 1); hold on
    end
  end
end
arrow(M(:, 1), blue, 'image of e1')
arrow(M(:, 2), orange, 'image of e2')
arrow(M(:, 3), green, 'image of e3')
c = M * [2; 2; 2];
plot(c(1), c(2), 'o', 'Color', black, 'MarkerSize', 9, 'DisplayName', 'corner (2, 2, 2)')
axis equal, xlim([-2 3.5]), ylim([-1.5 3]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A matrix with $m$ rows and $n$ columns takes vectors with $n$ components to vectors with $m$:

$$A : \mathbb{R}^n \to \mathbb{R}^m, \qquad A \text{ is } m \times n \tag{1}$$

The reading of 2.1 does not change: **the columns are where the $n$ basis arrows land**, and there are $n$ of them, each in $\mathbb{R}^m$.

From 3D to 2D something must be lost: some non-zero direction is sent to zero. From 2D to 3D, the image is at most a plane.

## Compute

```matlab
fprintf('corner: %s\n', show(c))
fprintf('direction sent to zero:\n%s\n', showm(special_solutions(M)))
```

```text
corner: [1.0000 1.0000]
direction sent to zero:
[ 0.5 ]
[ 0.5 ]
[   1 ]
```

A $3 \times 2$ matrix lays the plane into space:

```matlab
L = [1 0; 0 1; 1 1];
figure('Position', [100 100 700 600])
space(3, 25, 25)
planes([1 1 -1 0], {gray}, 3, 0.25)
for k = -2:2
  a = L * [k; -1.5]; b = L * [k; 1.5];
  plot3([a(1) b(1)], [a(2) b(2)], [a(3) b(3)], 'Color', gray, 'LineWidth', 0.8)
  e = L * [-1.5; k]; f2 = L * [1.5; k];
  plot3([e(1) f2(1)], [e(2) f2(2)], [e(3) f2(3)], 'Color', gray, 'LineWidth', 0.8)
end
arrow3(L(:, 1), blue), arrow3(L(:, 2), orange)
title('the plane, placed in space')
```

![Figure 2](lesson.m_images/cell-007-1.png)

## Check

The hidden direction explains why points coincide on the screen:

```matlab
N = special_solutions(M);
moved = [2; 2; 2] + 1.5 * N(:, 1);
fprintf('%s is drawn at %s\n', show(moved, 2), show(M * moved, 2))
check(norm(M * moved - c) < 1e-12, 'same place on the screen')
```

```text
[2.75 2.75 3.5] is drawn at [1 1]
```

### Answer

At $(1, 1)$.

## Limits

This oblique drawing is linear. A camera with perspective is not: far things shrink, which no single matrix on $(x, y, z)$ does (2.9 gives the trick).

## Exercises

1. What shape has a matrix from $\mathbb{R}^5$ to $\mathbb{R}^2$?
2. Which vector does $[1\;1\;1]$ send to zero, for instance?

### Solutions

1. $2 \times 5$.
2. $(1, -1, 0)$.

## Summary

- Shape $m \times n$: from $n$ dimensions to $m$.
- The columns are the images of the basis arrows.
- Going down in dimension loses directions; going up cannot fill the space.
