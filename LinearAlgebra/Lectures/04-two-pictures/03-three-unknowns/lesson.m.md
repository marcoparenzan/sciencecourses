# 4.3 Three unknowns: planes in space

**Question.** Where do the three planes $2x - y = 0$, $-x + 2y - z = -1$ and $-3y + 4z = 4$ meet?

**You need:** 1.6, 4.1, 4.2. **You get:** the two pictures with three unknowns.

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
figure('Position', [100 100 700 600])
space(3, 22, -60)
planes([2 -1 0 0; -1 2 -1 -1; 0 -3 4 4], {'#2a78d6', '#eb6834', '#1b9e5a'}, 3)
plot3(0, 0, 1, 'o', 'Color', '#000000', 'MarkerSize', 8)
xlabel('x'), ylabel('y'), zlabel('z'), title('the row picture: three planes')
```

![Figure 1](lesson.m_images/cell-003-1.png)

```matlab
A = [2 -1 0; -1 2 -1; 0 -3 4];
b = [0; -1; 4];

figure('Position', [100 100 700 600])
space(3.2, 20, -30)
arrow3(A(:, 1), '#2a78d6', 'column x')
arrow3(A(:, 2), '#eb6834', 'column y')
quiver3(0, 0, 0, b(1), b(2), b(3), 0, 'Color', '#000000', 'LineWidth', 6, 'DisplayName', 'b')
arrow3(A(:, 3), '#1b9e5a', 'column z')
legend('Location', 'northwest'), title('the column picture')
```

![Figure 2](lesson.m_images/cell-004-1.png)

In the first figure each **equation** is a plane, and two planes cut in a line that pierces the third. In the second each **unknown** owns an arrow, and we look for the weights that build $b$.

## Equations

$$\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-3&4\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix} = \begin{bmatrix}0\\-1\\4\end{bmatrix} \tag{1}$$

$$x\,a_1 + y\,a_2 + z\,a_3 = b \tag{2}$$

Look at $b$: it is the third column (in the figure the green arrow lies on the black one).

## Compute

```matlab
x = A \ b;
fprintf('solution: %s\n', show(x, 4))
```

```text
solution: [0 0 1]
```

## Check

Each plane contains the point:

```matlab
for i = 1:3
  fprintf('plane %d: %s = %d\n', i, num(A(i, :) * x), b(i))
end
check(norm(A * x - b) < 1e-12, 'A x = b')
```

```text
plane 1: 0 = 0
plane 2: -1 = -1
plane 3: 4 = 4
```

### Answer

At $(0, 0, 1)$: none of the first two arrows, one of the third.

## Limits

With more than three unknowns there is nothing to draw, but both readings stay: hyperplanes that meet, or $n$ arrows to combine.

## Exercises

1. Which $b$ makes $(1, 1, 1)$ the solution?
2. What do $x = 0$, $y = 0$, $z = 0$ meet in?

### Solutions

1. The sum of the columns, $(1, 0, 1)$.
2. The origin.

## Summary

- Rows: planes and their common point.
- Columns: arrows and the weights that reach $b$.
