# 10.7 Fitting a line, seen in both pictures

**Question.** In the picture of 10.6 the errors are vertical bars. Where is the error in the column picture?

**You need:** 10.6, 4.2. **You get:** regression as a projection in data space.

## The picture

The data are **one arrow** in $\mathbb{R}^4$, and the columns of $A$ are two more. We cannot draw four dimensions; here is the same with three points $(0,1)$, $(1,4)$, $(2,4)$:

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
```

```matlab
A = [1 0; 1 1; 1 2];
y = [1; 4; 4];
c = (A' * A) \ (A' * y);
p = A * c;
figure('Position', [100 100 700 600])
space(5, 18, -20)
planes([1 -2 1 0], {'#8c8c8c'}, 5, 0.35)
arrow3(A(:, 1), '#2a78d6', 'ones'), arrow3(A(:, 2), '#eb6834', 'x')
arrow3(y, '#000000', 'data y'), arrow3(p, '#1b9e5a', 'fit p')
plot3([p(1) y(1)], [p(2) y(2)], [p(3) y(3)], '--', 'Color', '#000000', 'LineWidth', 2)
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$y = \underbrace{A\hat x}_{p,\ \text{in } C(A)} + \underbrace{e}_{\perp\, C(A)} \tag{1}$$

The vertical bars of the plot are the **components** of the single arrow $e$. Pythagoras splits the data: $\lVert y\rVert^2 = \lVert p\rVert^2 + \lVert e\rVert^2$.

## Compute

```matlab
e = y - p;
fprintf('p = %s\n', show(p, 4))
fprintf('e = %s\n', show(e, 4))
fprintf('A^T e = %s\n', show(A' * e, 4))
```

```text
p = [1.5 3 4.5]
e = [-0.5 1 -0.5]
A^T e = [0 0]
```

## Check

```matlab
fprintf('%s = %s + %s\n', num(dot(y, y)), num(dot(p, p)), num(dot(e, e)))
check(norm(A' * e) < 1e-10 && abs(dot(y, y) - dot(p, p) - dot(e, e)) < 1e-10, 'right triangle')
```

```text
33 = 31.5 + 1.5
```

### Answer

It is the single arrow $e$ from the fit $p$ to the data $y$, at right angles to the plane of the columns.

## Limits

The statistics of regression reads the same split: explained and unexplained variation (22.2).

## Exercises

1. When is $e = 0$?
2. What is the dimension of the space where $e$ lives, with $n$ points and a line?

### Solutions

1. When the points are on a line.
2. $n - 2$.

## Summary

- Rows: points and vertical errors. Columns: one data arrow and its projection.
