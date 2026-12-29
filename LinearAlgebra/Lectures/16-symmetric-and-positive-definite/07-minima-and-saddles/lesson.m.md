# 16.7 Minima, maxima, saddles

**Question.** What is the origin for $f = x^2 + 4xy + y^2$?

**You need:** 16.5. **You get:** the second-derivative test in many variables.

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
figure('Position', [100 100 1200 450])
names = {'minimum', 'maximum', 'saddle'};
shapes = {@(x, y) (x * x + y * y) / 3 - 1, @(x, y) 1 - (x * x + y * y) / 3, @(x, y) (x * x + 4 * x * y + y * y) / 9};
azimuths = [-50 -50 -88];
for k = 1:3
  subplot(1, 3, k), space(2, 22, azimuths(k)), surface_of(shapes{k}, 2, 2, 30), title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Near a point where the gradient vanishes,

$$f(x_0 + h) \approx f(x_0) + \tfrac12 h^\mathsf{T}Hh, \qquad H_{ij} = \frac{\partial^2 f}{\partial x_i\partial x_j} \tag{1}$$

$H$ positive definite: minimum. Negative definite: maximum. Mixed signs: saddle.

## Compute

```matlab
H = [2 4; 4 2];
values = real(eig_sorted(H));
fprintf('eigenvalues of H: %s\n', show(values, 2))
F = @(x, y) x * x + 4 * x * y + y * y;
fprintf('f(1,1) = %d, f(1,-1) = %d\n', F(1, 1), F(1, -1))
```

```text
eigenvalues of H: [6 -2]
f(1,1) = 6, f(1,-1) = -2
```

## Check

```matlab
check(values(1) > 0 && values(2) < 0, 'mixed signs')
check(F(0.01, 0.01) > 0 && F(0.01, -0.01) < 0, 'up one way, down the other')
disp('a saddle')
```

```text
a saddle
```

### Answer

A saddle, although both pure second derivatives are positive.

## Limits

With a zero eigenvalue the test decides nothing.

## Exercises

1. Classify $x^2 + xy + y^2$.
2. And $-x^2 - 3y^2$.

### Solutions

1. Minimum.
2. Maximum.

## Summary

- The signs of the eigenvalues of the Hessian give the shape.
