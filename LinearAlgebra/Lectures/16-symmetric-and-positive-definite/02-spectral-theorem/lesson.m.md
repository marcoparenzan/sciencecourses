# 16.2 The spectral theorem

**Question.** Can $\begin{bmatrix}3&1\\1&3\end{bmatrix}$ be written as a sum of two projections with weights?

**You need:** 16.1, 9.3. **You get:** $A = Q\Lambda Q^\mathsf{T}$.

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
A = [3 1; 1 3];
[w, Q] = eig_sorted(A);
w = real(w); Q = real(Q);
x = [2; 0.5];
p1 = dot(Q(:, 1), x) * Q(:, 1);
p2 = dot(Q(:, 2), x) * Q(:, 2);
figure('Position', [100 100 600 600])
arrow(x, '#000000', 'x'), arrow(p1, '#2a78d6', 'part along q1'), arrow(p2, '#eb6834', 'part along q2')
arrow(A * x, '#1b9e5a', 'A x = 4 first + 2 second')
axis equal, grid on, legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Every real symmetric matrix has an orthonormal basis of eigenvectors, even with repeated eigenvalues:

$$A = Q\Lambda Q^\mathsf{T} = \sum_k \lambda_k q_k q_k^\mathsf{T} \tag{1}$$

Each $q_kq_k^\mathsf{T}$ projects onto one axis: split, stretch, add.

## Compute

```matlab
P1 = Q(:, 1) * Q(:, 1)';
P2 = Q(:, 2) * Q(:, 2)';
fprintf('eigenvalues %s\n', show(w, 2))
fprintf('P1 =\n%s\nP2 =\n%s\n', showm(P1), showm(P2))
```

```text
eigenvalues [4 2]
P1 =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
P2 =
[  0.5  -0.5 ]
[ -0.5   0.5 ]
```

## Check

```matlab
check(max(max(abs(w(1) * P1 + w(2) * P2 - A))) < 1e-9, 'A = 4 P1 + 2 P2')
check(max(max(abs(P1 + P2 - eye(2)))) < 1e-9, 'P1 + P2 = I')
disp('spectral decomposition')
```

```text
spectral decomposition
```

### Answer

$A = 4P_1 + 2P_2$, with $P_1, P_2$ the projections onto $(1,1)$ and $(1,-1)$.

## Limits

With repeated eigenvalues the axes can be chosen freely; the projection onto the whole eigenspace is unique.

## Exercises

1. $A^2$ from (1)?
2. $P_1P_2$?

### Solutions

1. $16P_1 + 4P_2$.
2. 0.

## Summary

- A symmetric matrix is a weighted sum of perpendicular projections.
