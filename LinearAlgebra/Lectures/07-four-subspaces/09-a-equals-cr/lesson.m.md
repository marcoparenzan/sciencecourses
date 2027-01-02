# 7.9 A = CR: independent columns times row echelon form

**Question.** In $\begin{bmatrix}2&4&-1&1\\1&2&3&4\\1&2&1&2\end{bmatrix}$ only some columns bring something new. How is the whole matrix built from them, and why are there as many independent rows as columns?

**You need:** 7.3, 7.5, 7.8. **You get:** a factorisation that shows the rank.

## The picture

The four columns are arrows in space. They all lie in one plane: two of them are enough.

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
A = [2 4 -1 1; 1 2 3 4; 1 2 1 2];
figure('Position', [100 100 700 600])
space(4, 20, -50)
arrow3(A(:, 2), '#8c8c8c', 'column 2')
arrow3(A(:, 1), '#2a78d6', 'column 1')
arrow3(A(:, 3), '#eb6834', 'column 3')
arrow3(A(:, 4), '#1b9e5a', 'column 4')
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

Go through the columns from left to right and keep each one that is **not** a combination of those already kept. Put the kept columns in $C$ ($m\times r$). Every column of $A$ is a combination of them; write its coefficients as the matching column of $R$ ($r\times n$):

$$A = CR \tag{1}$$

$R$ is the reduced row echelon form of $A$ (7.3) without its zero rows, and the columns of $C$ are the **pivot columns**.

Now read (1) **by rows**: each row of $A$ is a combination of the rows of $R$, with coefficients from $C$. The rows of $R$ are independent, because they contain the identity in the pivot columns; and because the columns of $C$ are independent, each row of $R$ is in turn a combination of the rows of $A$. So the row space has dimension $r$ too:

$$\text{row rank} = \text{column rank} = r \tag{2}$$

## Compute

```matlab
[E, pivots] = rref(A);
r = numel(pivots);
C = A(:, pivots);
R = E(1:r, :);
fprintf('pivot columns: %s, rank %d\n', show(pivots, 0), r)
fprintf('C =\n%s\n', showm(C))
fprintf('R =\n%s\n', showm(R))
```

```text
pivot columns: [1 3], rank 2
C =
[ 2  -1 ]
[ 1   3 ]
[ 1   1 ]
R =
[ 1  2  0  1 ]
[ 0  0  1  1 ]
```

## Check

The product gives $A$ back, and the transpose has the same rank.

```matlab
check(norm(C * R - A) < 1e-9, 'A = CR')
check(rank(A) == r && rank(A') == r, 'row rank = column rank')
fprintf('rank of A %d, of its transpose %d\n', rank(A), rank(A'))
```

```text
rank of A 2, of its transpose 2
```

### Answer

Columns 1 and 3 are enough. Column 2 is twice column 1, and column 4 is column 1 plus column 3: that is exactly what the rows of $R$ say, $(1,2,0,1)$ and $(0,0,1,1)$. Read by rows, the same product shows that $A$ has two independent rows, as many as its independent columns.

## Limits

$C$ is made of real columns of $A$, which keeps their meaning, but the decision "is this column new?" is fragile with rounded data: a pivot of $10^{-12}$ may be noise. The singular value decomposition measures how new each direction is (17.2, 17.5).

## Exercises

1. Write $C$ and $R$ for $\begin{bmatrix}1&2\\3&6\end{bmatrix}$.
2. All the columns of $A$ are independent. What are $C$ and $R$?

### Solutions

1. $C = \begin{bmatrix}1\\3\end{bmatrix}$, $R = \begin{bmatrix}1&2\end{bmatrix}$: the rank one piece of 7.8.
2. $C = A$ and $R = I$.

## Summary

- $A = CR$: the independent columns, times the recipe that rebuilds all of them.
- The same product read by rows gives row rank = column rank.
