# 17.2 Singular values and singular vectors

**Question.** Which perpendicular pair stays perpendicular under $A$?

**You need:** 17.1. **You get:** $Av_k = \sigma_k u_k$.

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

% An arrow in the plane from start to start + v.
function arrow(v, color, label, start, width)
  if nargin < 3, label = ''; end
  if nargin < 4, start = [0 0]; end
  if nargin < 5, width = 2; end
  quiver(start(1), start(2), v(1), v(2), 0, 'Color', color, 'LineWidth', width, 'DisplayName', label);
  hold on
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

function circle(radius, centre, color, width)
  if nargin < 1, radius = 1; end
  if nargin < 2, centre = [0 0]; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 1; end
  t = linspace(0, 2 * pi, 241);
  plot(centre(1) + radius * cos(t), centre(2) + radius * sin(t), 'Color', color, 'LineWidth', width); hold on
end

% Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive.
function [U, s, V] = svd_signed(A)
  [U, D, V] = svd(A, 'econ');
  s = diag(D)';
  for j = 1:numel(s)
    sizes = abs(U(:, j));
    lead = find(sizes >= max(sizes) - 1e-9, 1);
    if U(lead, j) < 0
      U(:, j) = -U(:, j);
      V(:, j) = -V(:, j);
    end
  end
end
```

```matlab
A = [3 0; 4 5];
[U, S, V] = svd_signed(A);
figure('Position', [100 100 1000 500])
subplot(1, 2, 1), circle(), arrow(V(:, 1), '#2a78d6', 'v1'), arrow(V(:, 2), '#eb6834', 'v2'), axis equal, xlim([-1.5 1.5]), ylim([-1.5 1.5]), legend('Location', 'southwest'), title('in')
subplot(1, 2, 2), arrow(A * V(:, 1), '#2a78d6', 'A v1'), arrow(A * V(:, 2), '#eb6834', 'A v2'), axis equal, xlim([-7 7]), ylim([-1 7]), legend('Location', 'southwest'), title('out')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

There are orthonormal $v_1, \dots$ (inputs) and $u_1, \dots$ (outputs) with

$$A v_k = \sigma_k u_k \tag{1}$$

The $v_k$ are eigenvectors of $A^\mathsf{T}A$, the $u_k = Av_k/\sigma_k$ of $AA^\mathsf{T}$.

## Compute

```matlab
fprintf('V =\n%s\n', showm(V))
fprintf('U =\n%s\n', showm(U))
```

```text
V =
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
U =
[ 0.3162   0.9487 ]
[ 0.9487  -0.3162 ]
```

## Check

```matlab
for k = 1:2
  check(norm(A * V(:, k) - S(k) * U(:, k)) < 1e-9, 'A v = s u')
end
check(abs(dot(U(:, 1), U(:, 2))) < 1e-9 && abs(dot(V(:, 1), V(:, 2))) < 1e-9, 'both pairs perpendicular')
check(abs(abs(V(1, 1)) - sqrt(0.5)) < 1e-9, '(1,1)')
disp('singular vectors')
```

```text
singular vectors
```

### Answer

$v_1 = (1,1)/\sqrt2$ and $v_2 = (1,-1)/\sqrt2$, up to sign.

## Limits

When $\sigma_1 = \sigma_2$ any perpendicular pair serves.

## Exercises

1. $A^\mathsf{T}u_k$?
2. Signs of $u_k$ and $v_k$?

### Solutions

1. $\sigma_k v_k$.
2. They can be flipped together.

## Summary

- Two orthonormal bases in which the matrix only stretches.
