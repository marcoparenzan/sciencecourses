# 17.7 The pseudoinverse

**Question.** What is the best "inverse" of $\begin{bmatrix}1&2\\2&4\end{bmatrix}$, and what is $x^+$ for $b = (5, 5)$?

**You need:** 17.4, 10.6, 7.7. **You get:** one formula for every system.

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
A = [1 2; 2 4];
b = [5; 5];
[U, S, V] = svd_signed(A);
Ap = (1 / S(1)) * V(:, 1) * U(:, 1)';
x = Ap * b;
figure('Position', [100 100 600 600])
plot([-1 4], [2 -0.5], 'Color', '#8c8c8c', 'DisplayName', 'all least squares solutions'), hold on
plot([-1 2], [-2 4], '--', 'Color', '#2a78d6', 'DisplayName', 'row space')
arrow(x, '#000000', 'x+, the shortest')
axis equal, xlim([-1 4]), ylim([-1 3]), grid on, legend('Location', 'northeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Invert what can be inverted:

$$A^+ = V\Sigma^+U^\mathsf{T}, \qquad \Sigma^+ = \mathrm{diag}(1/\sigma_1, \dots, 1/\sigma_r, 0, \dots) \tag{1}$$

$x^+ = A^+b$ is the **shortest** of all vectors that minimise $|Ax - b|$.

## Compute

```matlab
fprintf('A+ =\n%s\n', showm(Ap))
fprintf('x+ = %s, A x+ = %s\n', show(x, 2), show(A * x, 2))
```

```text
A+ =
[ 0.04  0.08 ]
[ 0.08  0.16 ]
x+ = [0.6 1.2], A x+ = [3 6]
```

## Check

```matlab
check(max(max(abs(Ap - 0.04 * A))) < 1e-9, 'A/25')
residual = A * x - b;
check(norm(A' * residual) < 1e-9, 'least squares')
check(abs(dot(x, [2; -1])) < 1e-9, 'in the row space: shortest')
disp('shortest least squares solution')
```

```text
shortest least squares solution
```

### Answer

$A^+ = A/25$ and $x^+ = (0.6, 1.2)$.

## Limits

$A^+$ jumps when a singular value passes through zero: in practice small ones are treated as zero on purpose.

## Exercises

1. $A^+$ for invertible $A$?
2. $AA^+$ is which projection?

### Solutions

1. $A^{-1}$.
2. Onto the column space.

## Summary

- The pseudoinverse solves what can be solved, as briefly as possible.
