# 6.4 Linear independence

**Question.** Are $(1,2,3)$, $(4,5,6)$ and $(7,8,9)$ independent?

**You need:** 6.3. **You get:** the test for redundant vectors.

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
a = [1; 2; 3]; b = [4; 5; 6]; c = [7; 8; 9];
figure('Position', [100 100 700 600])
space(10, 18, -35)
planes([1 -2 1 0], {'#8c8c8c'}, 10, 0.35)
arrow3(a, '#2a78d6', 'a'), arrow3(b, '#eb6834', 'b'), arrow3(c, '#1b9e5a', 'c')
legend('Location', 'northwest'), title('three arrows in one plane')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Vectors are **independent** when the only combination giving zero has all weights zero:

$$x_1 v_1 + \dots + x_k v_k = 0 \;\Rightarrow\; x_1 = \dots = x_k = 0 \tag{1}$$

That is: the null space of the matrix of columns is only $\{0\}$. Otherwise one vector is a combination of the others and adds nothing to the span.

## Compute

```matlab
M = [a b c];
N = special_solutions(M);
n = N(:, 1);
fprintf('rank %d; weights that give zero: %s\n', rank(M), show(n, 2))
```

```text
rank 2; weights that give zero: [1 -2 1]
```

## Check

```matlab
twice = 2 * b - a;
fprintf('2b - a = %s\n', show(twice, 0))
check(isequal(twice, c), 'c = 2b - a')
check(rank(M) == 2 && norm(M * n) < 1e-12, 'dependent')
```

```text
2b - a = [7 8 9]
```

### Answer

No: $c = 2b - a$.

## Limits

More than $n$ vectors of $\mathbb{R}^n$ are always dependent. No two of these three are multiples of each other: dependence is a property of the whole set.

## Exercises

1. Can a set containing the zero vector be independent?
2. Are $(1,0,0)$, $(1,1,0)$, $(1,1,1)$ independent?

### Solutions

1. No.
2. Yes: the matrix is triangular with non-zero diagonal.

## Summary

- Independent: no vector is built from the others.
- Test: the null space of the columns is zero.
