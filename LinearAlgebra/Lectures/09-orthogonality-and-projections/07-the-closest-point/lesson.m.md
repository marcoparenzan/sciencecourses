# 9.7 The closest point is found at right angles

**Question.** How far is $(1,2,6)$ from the plane $z = x + y$?

**You need:** 9.4, 1.6. **You get:** why the projection is the minimum, by Pythagoras.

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
b = [1; 2; 6]; p = [2; 3; 5]; q = [0; 3; 3];
figure('Position', [100 100 700 600])
space(6, 15, -5)
planes([1 1 -1 0], {'#8c8c8c'}, 6, 0.35)
plot3(b(1), b(2), b(3), 'o', 'Color', '#000000', 'MarkerSize', 8)
plot3(p(1), p(2), p(3), 'o', 'Color', '#1b9e5a', 'MarkerSize', 8)
plot3(q(1), q(2), q(3), 'o', 'Color', '#eb6834', 'MarkerSize', 8)
triangle = [b p q b];
plot3(triangle(1, :), triangle(2, :), triangle(3, :), 'Color', '#000000', 'LineWidth', 1.5)
text(b(1), b(2), b(3), ' b'), text(p(1), p(2), p(3), ' p'), text(q(1), q(2), q(3), ' q')
```

![Figure 1](lesson.m_images/cell-003-1.png)

$b$, its projection $p$ and any other point $q$ of the plane make a right triangle.

## Equations

$$\lVert b - q\rVert^2 = \lVert b - p\rVert^2 + \lVert p - q\rVert^2 \tag{1}$$

because $b - p$ is normal to the plane and $p - q$ lies in it. So $\lVert b - q\rVert$ is smallest when $q = p$. From the normal $n$:

$$\text{distance} = \frac{\lvert n\cdot b - d\rvert}{\lVert n\rVert} \tag{2}$$

## Compute

```matlab
n = [1; 1; -1];
distance = abs(dot(n, b)) / norm(n);
fprintf('distance = %s\n', num(distance))
S = @(a, c) dot(a - c, a - c);
fprintf('%d = %d + %d\n', S(b, q), S(b, p), S(p, q))
```

```text
distance = 1.7321
11 = 3 + 8
```

## Check

```matlab
check(S(b, q) == S(b, p) + S(p, q), 'Pythagoras')
check(abs(distance - sqrt(3)) < 1e-12 && abs(distance - sqrt(S(b, p))) < 1e-12, 'sqrt 3')
disp('the two formulas agree')
```

```text
the two formulas agree
```

### Answer

$\sqrt3 \approx 1.732$.

## Limits

This holds for the Euclidean length. In other norms the closest point need not be at a right angle, nor unique.

## Exercises

1. How far is the origin from $x+y+z = 3$?
2. What is the closest point?

### Solutions

1. $\sqrt3$.
2. $(1,1,1)$.

## Summary

- Right angle ⇒ shortest, by Pythagoras.
