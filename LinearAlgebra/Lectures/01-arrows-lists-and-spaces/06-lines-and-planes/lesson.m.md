# 1.6 Lines and planes through the origin, and away from it

**Question.** How far from the origin is the plane $x + 2y + 2z = 6$, and which of its points is the closest?

**You need:** 1.3, 1.5. **You get:** the two descriptions of lines and planes: by directions and by a normal.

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
```

```matlab
n = [1 2 2];
d = 6;
closest = d / dot(n, n) * n;
blue = '#2a78d6'; gray = '#8c8c8c'; black = '#000000';

figure
space(4, 20, 25)
planes([1 2 2 0; 1 2 2 6], {gray, blue}, 4)
arrow3(closest, black, 'to the closest point')
plot3(closest(1), closest(2), closest(3), 'o', 'Color', black)
xlabel('x'), ylabel('y'), zlabel('z'), title('grey: through the origin; blue: away from it')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**By directions** (a start and the arrows we may follow):

$$\text{line: } p + t\,u, \qquad \text{plane: } p + s\,u + t\,w \tag{1}$$

**By a normal** $n$ (the arrow at right angles):

$$n \cdot x = d \tag{2}$$

With $d = 0$ the set contains the origin; otherwise it is the same set, shifted. The closest point to the origin lies along $n$, at $x = c\,n$; putting it in (2) gives $c = d / (n\cdot n)$, so the distance is

$$\text{distance} = \frac{\lvert d \rvert}{\lVert n \rVert} \tag{3}$$

## Compute

```matlab
fprintf('closest point: %s\n', show(closest, 4))
fprintf('distance: %s\n', num(abs(d) / norm(n)))
```

```text
closest point: [0.6667 1.3333 1.3333]
distance: 2
```

The same plane by directions: two arrows at right angles to $n$.

```matlab
u = [2 -1 0]; w = [2 0 -1];
fprintf('n.u = %d, n.w = %d\n', dot(n, u), dot(n, w))
for s = -1:1
  x = closest + s * u + 2 * w;
  fprintf('%s  n.x = %s\n', show(x, 3), num(dot(n, x), 3))
  check(abs(dot(n, x) - d) < 1e-9, 'the point is on the plane')
end
```

```text
n.u = 0, n.w = 0
[2.667 2.333 -0.667]  n.x = 6
[4.667 1.333 -0.667]  n.x = 6
[6.667 0.333 -0.667]  n.x = 6
```

## Check

No other point of the plane is nearer:

```matlab
rng(1)
best = inf;
for i = 1:1000
  s = 4 * rand - 2; t = 4 * rand - 2;
  x = closest + s * u + t * w;
  best = min(best, norm(x));
end
fprintf('smallest of 1000 random points: %s\n', num(best))
check(best >= norm(closest) - 1e-12, 'no point is closer')
```

```text
smallest of 1000 random points: 2.0011
```

### Answer

The distance is 2, at the point $(2/3, 4/3, 4/3)$.

## Limits

In space one equation gives a plane, not a line: a line needs two equations (4.3), or a point and a direction.

## Exercises

1. Write the line through $(1, 1)$ with direction $(2, 1)$ as one equation.
2. How far from the origin is $3x + 4y = 10$?

### Solutions

1. The normal is $(1, -2)$: $x - 2y = -1$.
2. $10/5 = 2$.

## Summary

- Directions build a set; a normal tests membership.
- Through the origin: $d = 0$.
- The distance from the origin is $\lvert d\rvert / \lVert n\rVert$.
