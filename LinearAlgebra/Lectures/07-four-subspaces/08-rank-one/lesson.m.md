# 7.8 Rank one: the building block

**Question.** $\begin{bmatrix}2&1&3\\4&2&6\end{bmatrix}$ has six entries. How many numbers does it really need?

**You need:** 3.3, 7.5. **You get:** matrices made of one column and one row.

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
A = [2 1 3; 4 2 6];
figure('Position', [100 100 700 600])
space(4, 20, -50)
line_of_rows = [2; 1; 3] * [-1.3 1.3];
plot3(line_of_rows(1, :), line_of_rows(2, :), line_of_rows(3, :), 'Color', '#8c8c8c', 'LineWidth', 1, 'DisplayName', 'row space: a line')
arrow3(A(1, :), '#2a78d6', 'row 1')
quiver3(0, 0, 0, A(2, 1) * 0.999, A(2, 2) * 0.999, A(2, 3) * 0.999, 0, 'Color', '#eb6834', 'LineWidth', 1, 'DisplayName', 'row 2')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A matrix of rank 1 is an outer product:

$$A = u v^\mathsf{T}, \qquad A x = u\,(v \cdot x) \tag{1}$$

It reads how much of $v$ is in $x$ and returns that much of $u$. It needs $m + n$ numbers instead of $mn$. A matrix of rank $r$ is a sum of $r$ such pieces.

## Compute

```matlab
u = [1; 2]; v = [2; 1; 3];
product = u * v';
fprintf('%s\n', showm(product))
x = [1; 1; 1];
fprintf('A x = %s, u (v.x) = %s\n', show(A * x, 0), show(u * dot(v, x), 0))
fprintf('flattened directions:\n%s\n', showm(special_solutions(A)))
```

```text
[ 2  1  3 ]
[ 4  2  6 ]
A x = [6 12], u (v.x) = [6 12]
flattened directions:
[ -0.5  -1.5 ]
[    1     0 ]
[    0     1 ]
```

## Check

```matlab
check(isequal(product, A), 'A = u v^T')
check(rank(A) == 1 && size(special_solutions(A), 2) == 2, 'rank 1, null space a plane')
check(isequal(A * x, u * dot(v, x)), 'formula (1)')
```

### Answer

Four are enough: $u = (1,2)$ and $v = (2,1,3)$ have five numbers, one of which is a free scale.

## Limits

The pieces of a given matrix are not unique. The singular value decomposition picks the best ones (17.5).

## Exercises

1. What is $(uv^\mathsf{T})^2$?
2. How many numbers for a 1000×1000 matrix of rank 10 stored as pieces?

### Solutions

1. $(v\cdot u)\,uv^\mathsf{T}$.
2. 20000 instead of a million.

## Summary

- Rank one: one column times one row.
- Every matrix is a sum of as many of these as its rank.
