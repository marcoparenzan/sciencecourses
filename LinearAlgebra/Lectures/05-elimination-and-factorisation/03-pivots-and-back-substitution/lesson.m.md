# 5.3 Pivots and back substitution

**Question.** Solve $x + 2y + z = 2$, $3x + 8y + z = 12$, $4y + z = 2$ by hand, in a way a computer can follow.

**You need:** 5.2. **You get:** the algorithm that solves linear systems.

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
```

```matlab
A = [1 2 1; 3 8 1; 0 4 1];
b = [2; 12; 2];
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};

figure('Position', [100 100 1200 500])
subplot(1, 2, 1), space(4, 25, -55), planes([1 2 1 2; 3 8 1 12; 0 4 1 2], colours, 4)
plot3(2, 1, -2, 'o', 'Color', '#000000', 'MarkerSize', 8), title('the system')
subplot(1, 2, 2), space(4, 25, -55), planes([1 2 1 2; 0 2 -2 6; 0 0 5 -10], colours, 4)
plot3(2, 1, -2, 'o', 'Color', '#000000', 'MarkerSize', 8), title('after elimination')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The planes changed, the point did not.

## Equations

Work column by column. The entry we divide by is the **pivot**:

$$\left[\begin{array}{ccc|c}\mathbf{1}&2&1&2\\3&8&1&12\\0&4&1&2\end{array}\right] \to \left[\begin{array}{ccc|c}1&2&1&2\\0&\mathbf{2}&-2&6\\0&0&\mathbf{5}&-10\end{array}\right] \tag{1}$$

Then **back substitution**, from the last row up: $z = -2$, then $y$, then $x$.

## Compute

```matlab
function x = eliminate(u, c)
  n = numel(c);
  for k = 1:n
    fprintf('pivot %d: %s\n', k, num(u(k, k)))
    for i = k+1:n
      m = u(i, k) / u(k, k);
      u(i, k:n) = u(i, k:n) - m * u(k, k:n);
      c(i) = c(i) - m * c(k);
    end
  end
  x = zeros(n, 1);
  for i = n:-1:1
    s = c(i);
    for j = i+1:n, s = s - u(i, j) * x(j); end
    x(i) = s / u(i, i);
  end
end

solution = eliminate(A, b);
fprintf('solution: %s\n', show(solution, 4))
```

```text
pivot 1: 1
pivot 2: 2
pivot 3: 5
solution: [2 1 -2]
```

## Check

```matlab
fprintf('A x = %s\n', show(A * solution, 4))
check(norm(solution - [2; 1; -2]) < 1e-12, '(2, 1, -2)')
```

```text
A x = [2 12 2]
```

### Answer

$x = 2$, $y = 1$, $z = -2$. The pivots are 1, 2 and 5.

## Limits

The algorithm above divides by `u[k, k]`: it fails when a pivot is zero (5.4) and loses accuracy when one is tiny (20.3).

## Exercises

1. What is the product of the pivots?
2. Which row operations appear for a triangular $A$?

### Solutions

1. 10, the determinant (11.4).
2. None below the diagonal: go straight to back substitution.

## Summary

- Forward: make the matrix triangular, one pivot per column.
- Backward: solve from the last unknown.
