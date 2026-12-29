# 6.8 Spaces whose vectors are matrices

**Question.** Can every square matrix be split into a symmetric part and an antisymmetric one?

**You need:** 3.8, 6.6. **You get:** matrices as points of a space of their own.

## The picture

A symmetric movement stretches along perpendicular axes; an antisymmetric one turns by a right angle and stretches:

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
```

```matlab
A = [1 2; 4 3];
S = [1 3; 3 3];
K = [0 -1; 1 0];
figure('Position', [100 100 1200 400])
matrices = {A, S, K}; names = {'A', 'symmetric part', 'antisymmetric part'};
for i = 1:3
  M = matrices{i};
  subplot(1, 3, i), transformed_grid(M, 1), arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834')
  axis equal, xlim([-8 8]), ylim([-8 8]), title(names{i})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

$$A = \underbrace{\tfrac12(A + A^\mathsf{T})}_{S,\;S^\mathsf{T} = S} + \underbrace{\tfrac12(A - A^\mathsf{T})}_{K,\;K^\mathsf{T} = -K} \tag{1}$$

The $n\times n$ matrices form a space of dimension $n^2$. Symmetric ones are a subspace of dimension $n(n+1)/2$, antisymmetric ones of dimension $n(n-1)/2$.

## Compute

```matlab
sym_part = (A + A') / 2;
anti = (A - A') / 2;
fprintf('%s\n+\n%s\n', showm(sym_part), showm(anti))
for n = [2 3 10]
  fprintf('n = %d: %d = %d + %d\n', n, n * n, n * (n + 1) / 2, n * (n - 1) / 2)
end
```

```text
[ 1  3 ]
[ 3  3 ]
+
[ 0  -1 ]
[ 1   0 ]
n = 2: 4 = 3 + 1
n = 3: 9 = 6 + 3
n = 10: 100 = 55 + 45
```

## Check

```matlab
check(isequal(sym_part, S) && isequal(anti, K), 'the two parts')
check(isequal(sym_part + anti, A), 'they add up to A')
disp('split')
```

```text
split
```

### Answer

Yes, in exactly one way, by (1).

## Limits

The product of two symmetric matrices is usually not symmetric: the subspace is closed under sums, not under multiplication.

## Exercises

1. What is on the diagonal of an antisymmetric matrix?
2. Dimension of the diagonal 3×3 matrices?

### Solutions

1. Zeros.
2. 3.

## Summary

- Matrices can be added and scaled: they are vectors.
- Symmetric and antisymmetric matrices are complementary subspaces.
