# 16.3 Quadratic forms

**Question.** What shape is $z = 2x^2 + 2xy + 2y^2$?

**You need:** 16.2. **You get:** $x^\mathsf{T}Ax$ and its surface.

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

% 3-D axes: a box of half side radius, seen from this direction.
function space(radius, elevation, azimuth)
  hold on
  view(azimuth + 90, elevation);
  xlim(radius * 4 / 3 * [-1 1]); ylim(radius * 4 / 3 * [-1 1]); zlim(radius * [-1 1]);
  grid on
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

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end

% The surface z = f(x, y) over a square of half side extent, darker where it is lower, cut at -top and top.
function surface_of(f, extent, top, cells)
  if nargin < 4, cells = 40; end
  paint = [42 120 214];
  at = -extent + 2 * extent * (0:cells) / cells;
  for i = 1:cells
    for j = 1:cells
      x = [at(i) at(i+1) at(i+1) at(i)]; y = [at(j) at(j) at(j+1) at(j+1)];
      corners = zeros(4, 3);
      for k = 1:4, corners(k, :) = [x(k) y(k) f(x(k), y(k))]; end
      corners = clip(corners, 3, 1, top);
      corners = clip(corners, 3, -1, top);
      if size(corners, 1) < 3, continue, end
      light = min(max(0.5 + mean(corners(:, 3)) / (2 * top), 0), 1);
      rgb = floor(paint * (1 - light) * 0.9 + paint * light + (255 - paint) * light * 0.6) / 255;
      fill3(corners(:, 1)', corners(:, 2)', corners(:, 3)', rgb, 'FaceAlpha', 0.85, 'EdgeColor', '#8c8c8c', 'LineWidth', 0.2); hold on
    end
  end
end
```

```matlab
figure('Position', [100 100 700 600])
space(4, 25, -50)
surface_of(@(x, y) (2 * x * x + 2 * x * y + 2 * y * y) / 5 - 2, 3, 4)
title('the bowl, lowered and scaled by 1/5')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Ax = \sum_{ij} a_{ij}x_ix_j, \qquad A = \begin{bmatrix}2&1\\1&2\end{bmatrix} \tag{1}$$

Only the symmetric part counts. In eigen-coordinates $y = Q^\mathsf{T}x$ the cross terms vanish:

$$x^\mathsf{T}Ax = \sum_k \lambda_k y_k^2 \tag{2}$$

Here $3y_1^2 + y_2^2$: a bowl, steeper along $(1,1)$.

## Compute

```matlab
A = [2 1; 1 2];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
p = [0.7; -0.4];
y = Q' * p;
fprintf('x^T A x = %s\n', num(p' * A * p))
fprintf('sum of lambda y^2 = %s\n', num(w(1) * y(1) * y(1) + w(2) * y(2) * y(2)))
```

```text
x^T A x = 0.74
sum of lambda y^2 = 0.74
```

## Check

```matlab
check(abs(p' * A * p - (w(1) * y(1) * y(1) + w(2) * y(2) * y(2))) < 1e-9, 'same value')
check(abs(w(1) - 3) < 1e-9 && abs(w(2) - 1) < 1e-9, '3 and 1')
disp('a bowl')
```

```text
a bowl
```

### Answer

A bowl with its bottom at the origin, curving 3 along $(1,1)$ and 1 along $(1,-1)$.

## Limits

Forms see only second-degree terms: no tilt, no shift.

## Exercises

1. The symmetric matrix of $x^2 + 4xy$?
2. Shape of $x^2 - y^2$?

### Solutions

1. $\begin{bmatrix}1&2\\2&0\end{bmatrix}$.
2. A saddle.

## Summary

- A quadratic form is a sum of squares along the eigen-axes.
