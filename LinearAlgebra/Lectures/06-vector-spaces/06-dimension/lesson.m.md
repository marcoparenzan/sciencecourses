# 6.6 Dimension

**Question.** What is the dimension of the plane $x + y + z = 0$?

**You need:** 6.5. **You get:** the one number that measures the size of a space.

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
figure('Position', [100 100 700 600])
space(2, 22, 20)
planes([1 1 1 0], {'#8c8c8c'}, 2, 0.35)
arrow3([-1 1 0], '#2a78d6', 'basis 1'), arrow3([-1 0 1], '#eb6834')
arrow3([1 -1 0], '#1b9e5a', 'basis 2'), arrow3([1 1 -2], '#000000')
legend('Location', 'northwest'), title('two bases of the same plane, two arrows each')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

**All bases of a space have the same number of elements.** That number is the **dimension**. In a space of dimension $d$:

- more than $d$ vectors are dependent;
- fewer than $d$ cannot span;
- $d$ independent vectors are automatically a basis.

## Compute

The plane is the null space of the $1\times3$ matrix $[1\;1\;1]$:

```matlab
basis = special_solutions([1 1 1]);
fprintf('%s\n', showm(basis))
fprintf('dimension %d\n', size(basis, 2))
```

```text
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
dimension 2
```

## Check

A second basis must be expressible with the first, and the two together still have rank 2:

```matlab
both = [basis [1; -1; 0] [1; 1; -2]];
fprintf('rank of the four vectors: %d\n', rank(both))
check(size(basis, 2) == 2 && rank(both) == 2, 'dimension 2')
```

```text
rank of the four vectors: 2
```

### Answer

2: a plane needs two numbers to say where we are.

## Limits

Some spaces need infinitely many basis elements, such as all polynomials. Part 19 and part 24 touch them.

## Exercises

1. What is the dimension of $\{0\}$?
2. Of the solutions of $x + y + z + w = 0$?

### Solutions

1. 0: the empty basis.
2. 3.

## Summary

- Dimension: the number of elements of any basis.
- It counts the independent directions.
