# 9.4 Projection onto a plane and onto a subspace

**Question.** Which point of the plane spanned by $(1,0,1)$ and $(0,1,1)$ is closest to $b = (1,2,6)$?

**You need:** 9.3, 3.8. **You get:** the normal equations.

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
```

```matlab
A = [1 0; 0 1; 1 1];
b = [1; 2; 6];
AtA = A' * A;
xhat = AtA \ (A' * b);
p = A * xhat;
figure('Position', [100 100 700 600])
space(5.5, 30, -70)
planes([1 1 -1 0], {'#8c8c8c'}, 5.5, 0.35)
arrow3(A(:, 1), '#2a78d6'), arrow3(A(:, 2), '#eb6834')
arrow3(b, '#000000', 'b'), arrow3(p, '#1b9e5a', 'p')
plot3([p(1) b(1)], [p(2) b(2)], [p(3) b(3)], '--', 'Color', '#000000', 'LineWidth', 1.5)
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The point of $C(A)$ is $p = A\hat x$. The error must be at right angles to **every** column: $A^\mathsf{T}(b - A\hat x) = 0$. These are the **normal equations**:

$$A^\mathsf{T}A\,\hat x = A^\mathsf{T}b \tag{1}$$

With independent columns, $A^\mathsf{T}A$ is invertible and $P = A(A^\mathsf{T}A)^{-1}A^\mathsf{T}$.

## Compute

```matlab
fprintf('A^T A =\n%s\n', showm(AtA))
fprintf('x = %s, p = %s\n', show(xhat, 2), show(p, 2))
e = b - p;
fprintf('e = %s\n', show(e, 2))
```

```text
A^T A =
[ 2  1 ]
[ 1  2 ]
x = [2 3], p = [2 3 5]
e = [-1 -1 1]
```

## Check

```matlab
fprintf('A^T e = %s\n', show(A' * e, 2))
check(norm(A' * e) < 1e-12, 'perpendicular')
check(norm(p - [2; 3; 5]) < 1e-12, '(2, 3, 5)')
```

```text
A^T e = [0 0]
```

### Answer

$p = (2,3,5)$, that is $2a_1 + 3a_2$.

## Limits

$A$ is not square, so $A^{-1}$ does not exist and (1) cannot be simplified. Forming $A^\mathsf{T}A$ loses accuracy (20.4).

## Exercises

1. What is $P$ when $A$ is square and invertible?
2. When is $\hat x$ not unique?

### Solutions

1. $I$.
2. When the columns are dependent.

## Summary

- Error ⊥ column space.
- $A^\mathsf{T}A\hat x = A^\mathsf{T}b$.
