# 16.5 Positive definite: five tests

**Question.** Is $\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{bmatrix}$ positive definite?

**You need:** 16.3, 5.3, 11.4. **You get:** equivalent tests.

## The picture

The set $x^\mathsf{T}Ax = 1$ is an ellipsoid when $A$ is positive definite. Its axes:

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

% Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive.
function [w, v] = eig_sorted(A)
  [V, D] = eig(A);
  w = diag(D);
  [~, order] = sortrows([-round(real(w) * 1e9) / 1e9, -imag(w)]);
  w = w(order); v = V(:, order);
  for j = 1:size(v, 2)
    magnitude = abs(v(:, j));
    k = find(magnitude >= max(magnitude) - 1e-9, 1);
    v(:, j) = v(:, j) * (conj(v(k, j)) / abs(v(k, j)));
  end
end
```

```matlab
A = [2 -1 0; -1 2 -1; 0 -1 2];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
figure('Position', [100 100 700 600])
space(1.1, 35, -15)
colours = {'#2a78d6', '#eb6834', '#1b9e5a'};
for k = 1:3, arrow3(Q(:, k) / sqrt(w(k)), colours{k}, sprintf('λ = %s', num(w(k), 3))), end
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

For symmetric $A$ these are equivalent:

1. $x^\mathsf{T}Ax > 0$ for every $x \ne 0$
2. every eigenvalue is positive
3. every pivot is positive
4. every leading determinant is positive
5. $A = R^\mathsf{T}R$ with independent columns in $R$

## Compute

```matlab
minors = [det(A(1, 1)) det(A(1:2, 1:2)) det(A)];
pivots = [minors(1), minors(2) / minors(1), minors(3) / minors(2)];
fprintf('eigenvalues        %s\n', show(w, 4))
fprintf('leading determinants %s\n', show(minors, 4))
fprintf('pivots             %s\n', show(pivots, 4))
L = chol(A, 'lower');
fprintf('L with A = L L^T =\n%s\n', showm(L))
```

```text
eigenvalues        [3.4142 2 0.5858]
leading determinants [2 3 4]
pivots             [2 1.5 1.3333]
L with A = L L^T =
[  1.4142        0       0 ]
[ -0.7071   1.2247       0 ]
[       0  -0.8165  1.1547 ]
```

## Check

```matlab
check(all(w > 0) && all(minors > 0) && all(pivots > 0), 'all positive')
check(max(max(abs(L * L' - A))) < 1e-12, 'factor')
rng(3)
for k = 1:200
  x = randn(3, 1);
  check(x' * A * x > 0, 'positive form')
end
disp('positive definite')
```

```text
positive definite
```

### Answer

Yes: eigenvalues $2-\sqrt2$, 2, $2+\sqrt2$ and pivots $2, 3/2, 4/3$ are all positive.

## Limits

Checking many random $x$ proves nothing; the other tests do.

## Exercises

1. Is $I$ positive definite?
2. Positive entries: is that enough?

### Solutions

1. Yes.
2. No: $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ has eigenvalue $-1$.

## Summary

- Positive definite: every direction curves upwards.
