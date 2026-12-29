# 5.6 A = LU

**Question.** Elimination turned $A$ into $U$. What turns $U$ back into $A$?

**You need:** 5.2. **You get:** the first great factorisation.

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
A = [1 2 1; 3 8 1; 0 4 1];
L = [1 0 0; 3 1 0; 0 2 1];
U = [1 2 1; 0 2 -2; 0 0 5];

figure('Position', [100 100 1200 380])
matrices = {A, L, U}; names = {'A', 'L: below', 'U: above'};
for k = 1:3
  M = matrices{k};
  subplot(1, 3, k)
  imagesc([0.5 2.5], [0.5 2.5], flipud(M)), axis xy, caxis([-8 8]), colormap('viridis'), hold on
  for i = 1:3
    for j = 1:3, text(j - 1 + 0.4, 2.45 - (i - 1), num(M(i, j))), end
  end
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

From $E_{32}E_{21}A = U$, undo the steps in reverse order:

$$A = E_{21}^{-1}E_{32}^{-1}\,U = LU \tag{1}$$

$L$ is lower triangular with ones on the diagonal, and **its entries are exactly the multipliers**: 3 in position (2,1), 2 in position (3,2).

## Compute

```matlab
fprintf('L U =\n%s\n', showm(L * U))
total = zeros(3);
for k = 1:3, total = total + L(:, k) * U(k, :); end
fprintf('as a sum of pieces:\n%s\n', showm(total))
```

```text
L U =
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
as a sum of pieces:
[ 1  2  1 ]
[ 3  8  1 ]
[ 0  4  1 ]
```

## Check

```matlab
check(isequal(L * U, A), 'L U = A')
fprintf('det A = %s, product of the pivots = %d\n', num(det(A), 2), U(1, 1) * U(2, 2) * U(3, 3))
```

```text
det A = 10, product of the pivots = 10
```

### Answer

The lower triangular matrix $L$ of the multipliers: $A = LU$.

## Limits

Without row exchanges not every invertible matrix has an LU factorisation: $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ has none. See 5.7.

## Exercises

1. Factor $\begin{bmatrix}2&1\\6&8\end{bmatrix}$.
2. How can the pivots be taken out of $U$?

### Solutions

1. $L = \begin{bmatrix}1&0\\3&1\end{bmatrix}$, $U = \begin{bmatrix}2&1\\0&5\end{bmatrix}$.
2. $A = LDU'$ with $D$ diagonal and $U'$ with ones.

## Summary

- Elimination is the factorisation $A = LU$.
- $L$ stores the multipliers, $U$ the pivots.
