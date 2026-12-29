# 10.8 Fitting curves and planes

**Question.** Can least squares, which is linear, fit a parabola?

**You need:** 10.6. **You get:** linear in the unknowns, not in the data.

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

% A number as 1.23E-4, with at most two decimals.
function s = sci(x)
  parts = strsplit(sprintf('%.2E', x), 'E');
  s = sprintf('%sE%+d', regexprep(parts{1}, '\.?0+$', ''), str2double(parts{2}));
end
```

```matlab
x = [0; 1; 2; 3]; y = [1; 3; 4; 4];
A = [ones(4, 1) x x.^2];
c = (A' * A) \ (A' * y);
figure
t = linspace(-0.5, 3.5);
plot(t, c(1) + c(2) * t + c(3) * t.^2, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', 'parabola'), hold on
plot(x, y, 'o', 'Color', '#000000', 'MarkerSize', 8)
grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

```matlab
px = [0; 1; 0; 1]; py = [0; 0; 1; 1]; z = [1; 3; 2; 5];
B = [ones(4, 1) px py];
w = (B' * B) \ (B' * z);
figure('Position', [100 100 700 600])
space(5, 22, -100)
planes([w(2) w(3) -1 -w(1)], {'#8c8c8c'}, 5, 0.35)
for i = 1:4
  plot3(px(i), py(i), z(i), 'o', 'Color', '#000000', 'MarkerSize', 6)
  plot3([px(i) px(i)], [py(i) py(i)], [z(i) w(1) + w(2) * px(i) + w(3) * py(i)], 'Color', '#eb6834', 'LineWidth', 2)
end
title('best plane through four points')
```

![Figure 2](lesson.m_images/cell-004-1.png)

## Equations

The model only needs to be linear in the **unknowns**:

$$y = c_0 + c_1 x + c_2 x^2, \qquad z = w_0 + w_1 x + w_2 y \tag{1}$$

The columns of $A$ are the functions $1, x, x^2$ sampled at the data.

## Compute

```matlab
fprintf('parabola: %s\n', show(c, 4))
fprintf('plane:    %s\n', show(w, 4))
```

```text
parabola: [1 2.5 -0.5]
plane:    [0.75 2.5 1.5]
```

## Check

```matlab
r = y - A * c;
fprintf('parabola residual %s\n', sci(norm(r)))
check(norm(c - [1; 2.5; -0.5]) < 1e-10 && norm(r) < 1e-10, 'exact parabola')
check(norm(w - [0.75; 2.5; 1.5]) < 1e-10, 'plane')
```

```text
parabola residual 2.64E-15
```

### Answer

Yes: $y = 1 + 2.5x - 0.5x^2$, which here passes through all four points.

## Limits

A model with the unknown in an exponent, $y = e^{kx}$, is not linear in $k$. A polynomial of high degree fits everything and predicts nothing (22.4).

## Exercises

1. How would you fit $y = a\sin x + b\cos x$?
2. Which degree interpolates four points?

### Solutions

1. Columns $\sin x_i$ and $\cos x_i$.
2. Three.

## Summary

- Any linear combination of chosen functions can be fitted.
