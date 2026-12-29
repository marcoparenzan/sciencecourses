# 7.3 Reduced row echelon form

**Question.** What is left of $\begin{bmatrix}1&2&2&2\\2&4&6&8\\3&6&8&10\end{bmatrix}$ when elimination goes as far as it can?

**You need:** 5.5. **You get:** pivots, free columns, and the null space read off.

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
A = [1 2 2 2; 2 4 6 8; 3 6 8 10];
[R, pivots] = rref(A);
figure('Position', [100 100 1000 360])
matrices = {A, R}; names = {'A', 'R = rref(A)'};
for k = 1:2
  M = matrices{k};
  subplot(1, 2, k)
  imagesc([0.5 3.5], [0.5 2.5], flipud(M)), axis xy, caxis([-10 10]), colormap('viridis'), hold on
  for i = 1:3
    for j = 1:4, text(j - 1 + 0.4, 2.45 - (i - 1), num(M(i, j), 1)), end
  end
  title(names{k})
end
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

In the **reduced row echelon form** every pivot is 1, is the only non-zero of its column, and each pivot is to the right of the one above.

$$R = \begin{bmatrix}1&2&0&-2\\0&0&1&2\\0&0&0&0\end{bmatrix} \tag{1}$$

Columns 1 and 3 have **pivots**; columns 2 and 4 are **free**. A free column is a combination of the pivot columns before it, with the weights written in $R$.

## Compute

```matlab
fprintf('%s\n', showm(R))
fprintf('pivot columns (from 0): %s\n', show(pivots - 1, 0))
fprintf('null space:\n%s\n', showm(special_solutions(A)))
```

```text
[ 1  2  0  -2 ]
[ 0  0  1   2 ]
[ 0  0  0   0 ]
pivot columns (from 0): [0 2]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

The relations read in $R$ hold for the columns of $A$:

```matlab
c2 = 2 * A(:, 1);
c4 = -2 * A(:, 1) + 2 * A(:, 3);
fprintf('2 col1 = %s, -2 col1 + 2 col3 = %s\n', show(c2, 0), show(c4, 0))
check(isequal(c2, A(:, 2)) && isequal(c4, A(:, 4)), 'free columns')
check(isequal(pivots, [1 3]), 'pivots 1 and 3')
```

```text
2 col1 = [2 4 6], -2 col1 + 2 col3 = [2 8 10]
```

### Answer

The matrix (1), with two pivots: the rank is 2.

## Limits

$R$ is unique, but in floating point the decision "this is zero" uses a tolerance, and the form is fragile. For numerical rank use singular values (17.8).

## Exercises

1. What is the rref of an invertible matrix?
2. How many special solutions has a 3×4 matrix of rank 2?

### Solutions

1. $I$.
2. Two, one for each free column.

## Summary

- rref shows pivots, free variables and dependencies at a glance.
- Row operations keep the relations among columns.
