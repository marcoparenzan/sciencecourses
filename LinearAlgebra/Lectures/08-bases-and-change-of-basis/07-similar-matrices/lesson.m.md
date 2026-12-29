# 8.7 Similar matrices: one movement, many tables

**Question.** $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ and $\begin{bmatrix}3&0\\1&1\end{bmatrix}$ look different. Can they be the same movement?

**You need:** 8.5. **You get:** what stays when the basis changes.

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

% The square grid of side 1, after the 2 by 2 matrix A has moved it.
function transformed_grid(A, extent, color, width)
  if nargin < 2, extent = 3; end
  if nargin < 3, color = '#8c8c8c'; end
  if nargin < 4, width = 0.8; end
  for k = -extent:extent
    p = A * [k k; -extent extent];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width); hold on
    p = A * [-extent extent; k k];
    plot(p(1, :), p(2, :), 'Color', color, 'LineWidth', width);
  end
end

% The eigenvalues of a matrix that has real ones, the largest first.
function s = eigen_text(A)
  values = sort(real(eig(A)), 'descend');
  s = '[';
  for k = 1:numel(values)
    if k > 1, s = [s ', ']; end
    s = [s num(values(k)) '+0j'];
  end
  s = [s ']'];
end
```

```matlab
A = [2 1; 1 2];
M = [3 0; 1 1];
B = [2 -1; 1 1];

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(A, 2), arrow(A(:, 1), '#2a78d6'), arrow(A(:, 2), '#eb6834'), axis equal, xlim([-7 7]), ylim([-7 7]), title('first table')
subplot(1, 2, 2), transformed_grid(M, 2), arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834'), axis equal, xlim([-7 7]), ylim([-7 7]), title('second table')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$A$ and $M$ are **similar** when $M = B^{-1}AB$ for an invertible $B$: the same map, written in the basis $B$. Similar matrices share

$$\det M = \det A, \qquad \operatorname{tr} M = \operatorname{tr} A \tag{1}$$

where the trace $\operatorname{tr}$ is the sum of the diagonal. They share the rank and the eigenvalues too.

## Compute

```matlab
similar = inv(B) * (A * B);
fprintf('%s\n', showm(similar))
names = {'A', 'M'}; matrices = {A, M};
for k = 1:2
  X = matrices{k};
  fprintf('%s: trace %s, det %s, eigenvalues %s\n', names{k}, num(trace(X), 2), num(det(X), 2), eigen_text(X))
end
```

```text
[ 3  0 ]
[ 1  1 ]
A: trace 4, det 3, eigenvalues [3+0j, 1+0j]
M: trace 4, det 3, eigenvalues [3+0j, 1+0j]
```

## Check

```matlab
check(max(max(abs(similar - M))) < 1e-12, 'M = B^-1 A B')
check(abs(trace(A) - trace(M)) < 1e-12 && abs(det(A) - det(M)) < 1e-12, 'invariants')
disp('similar')
```

```text
similar
```

### Answer

Yes: with $B$ made of $(2,1)$ and $(-1,1)$ the first becomes the second.

## Limits

Equal trace and determinant do not guarantee similarity: $I$ and the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ have both equal, yet $B^{-1}IB = I$ always.

## Exercises

1. Is $2I$ similar to any other matrix?
2. Show that $\det(B^{-1}AB) = \det A$.

### Solutions

1. No: $B^{-1}(2I)B = 2I$.
2. Determinants multiply (11.6), and $\det B^{-1}\det B = 1$.

## Summary

- Similar matrices are one map in different bases.
- Trace, determinant, rank and eigenvalues belong to the map, not to the table.
