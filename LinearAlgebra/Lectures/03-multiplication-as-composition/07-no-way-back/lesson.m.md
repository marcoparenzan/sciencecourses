# 3.7 When there is no way back

**Question.** Can the movement $\begin{bmatrix}2&1\\4&2\end{bmatrix}$ be undone?

**You need:** 3.6. **You get:** three equivalent signs that a matrix is singular.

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
A = [2 1; 4 2];
blue = '#2a78d6'; orange = '#eb6834';

figure('Position', [100 100 900 450])
subplot(1, 2, 1), transformed_grid(eye(2), 2), arrow([1 0], blue), arrow([0 2], orange), axis equal, xlim([-4 4]), ylim([-4 4]), title('two different arrows')
subplot(1, 2, 2), transformed_grid(A, 2), arrow(A * [1; 0], blue, '', [0 0], 5), arrow(A * [0; 2], orange), axis equal, title('one image')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The whole grid is squeezed onto one line, and the blue and orange arrows land on the same place.

## Equations

If $Au = Av$ with $u \neq v$, no matrix can know where to send the point back. Then $w = u - v \neq 0$ with

$$Aw = 0 \tag{1}$$

For a square matrix these say the same thing:

| Sign | Meaning |
|---|---|
| $Aw = 0$ for some $w \neq 0$ | a direction is flattened |
| the columns are dependent | they fill less than the whole space |
| $\det A = 0$ | areas become zero (11.1) |

Such a matrix is **singular**.

## Compute

```matlab
fprintf('A (1, 0) = %s, A (0, 2) = %s\n', show(A * [1; 0]), show(A * [0; 2]))
fprintf('flattened direction:\n%s\n', showm(special_solutions(A)))
fprintf('rank %d, determinant %s\n', rank(A), num(det(A)))
if rank(A) < 2
  disp('Inverse: the matrix is singular')
else
  inv(A); disp('inverted')
end
```

```text
A (1, 0) = [2.0000 4.0000], A (0, 2) = [2.0000 4.0000]
flattened direction:
[ -0.5 ]
[    1 ]
rank 1, determinant 0
Inverse: the matrix is singular
```

## Check

```matlab
N = special_solutions(A);
w = N(:, 1);
check(norm(A * w) < 1e-12 && norm(w) > 0, 'A w = 0')
check(isequal(A * [1; 0], A * [0; 2]), 'same image')
disp('singular')
```

```text
singular
```

### Answer

No: different points have the same image.

## Limits

On a computer a matrix is rarely exactly singular. $\begin{bmatrix}2&1\\4&2.000001\end{bmatrix}$ has an inverse with huge entries, and it magnifies errors (4.8, 17.8).

## Exercises

1. Is $\begin{bmatrix}1&2\\3&4\end{bmatrix}$ singular?
2. Can a projection other than $I$ be inverted?

### Solutions

1. No: $\det = -2$.
2. No: it sends some direction to zero.

## Summary

- Singular: flattens something, so cannot be undone.
- Signs: a non-zero solution of $Aw = 0$, dependent columns, zero determinant.
