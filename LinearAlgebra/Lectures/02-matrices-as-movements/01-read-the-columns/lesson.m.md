# 2.1 Read the columns: where the basis arrows land

**Question.** A movement of the plane sends the arrow one step to the right to $(2, 1)$, and the arrow one step up to $(-1, 1)$. Where does it send the point $(2, 3)$?

**You need:** adding arrows and scaling them (1.2), linear combinations (1.3). **You get:** how to read a matrix as a picture: each column is the place where a basis arrow lands.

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
```

```matlab
A = [2 -1; 1 1];
e1 = [1 0]; e2 = [0 1];
blue = '#2a78d6'; orange = '#eb6834';

figure('Position', [100 100 900 420])
subplot(1, 2, 1)
transformed_grid(eye(2))
arrow(e1, blue), arrow(e2, orange)
axis equal, xlim([-4 5]), ylim([-4 5]), title('before')

subplot(1, 2, 2)
transformed_grid(A)
arrow(A * e1', blue), arrow(A * e2', orange)
axis equal, xlim([-4 5]), ylim([-4 5]), title('after')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Blue is the step to the right, orange the step up. After the movement the squares of the grid have become parallelograms, all equal to the one spanned by the blue and orange arrows.

| Symbol | Meaning |
|---|---|
| $e_1, e_2$ | the basis arrows $(1,0)$ and $(0,1)$ |
| $A$ | the matrix of the movement |
| $Av$ | the arrow where $v$ lands |

## Equations

Every arrow is a number of steps to the right and a number of steps up:

$$v = x\,e_1 + y\,e_2 \tag{1}$$

The movement is **linear**: it keeps sums and multiples. So the recipe (1) survives it, with the basis arrows replaced by their images:

$$Av = x\,(Ae_1) + y\,(Ae_2) \tag{2}$$

Two arrows, $Ae_1$ and $Ae_2$, therefore tell everything. Written side by side they are the matrix:

$$A = \begin{bmatrix} 2 & -1 \\ 1 & 1 \end{bmatrix}, \qquad Ae_1 = \begin{bmatrix}2\\1\end{bmatrix}, \quad Ae_2 = \begin{bmatrix}-1\\1\end{bmatrix} \tag{3}$$

**The first column is where $e_1$ lands, the second where $e_2$ lands.**

## Compute

Walk 2 steps along the blue image and then 3 along the orange one:

```matlab
a1 = A(:, 1)'; a2 = A(:, 2)';
along = 2 * a1; up = 3 * a2;
black = '#000000';

figure
transformed_grid(A, 4, '#d0d0d0')
arrow(along, blue, '2 A e1')
arrow(up, orange, '3 A e2', along)
arrow(A * [2; 3], black, 'A (2, 3)')
axis equal, xlim([-3 6]), ylim([-1 7]), legend('Location', 'northwest')

fprintf('A =\n%s\n', showm(A))
fprintf('A (2, 3) = %s\n', show(A * [2; 3], 2))
```

```text
A =
[ 2  -1 ]
[ 1   1 ]
A (2, 3) = [1 5]
```

![Figure 2](lesson.m_images/cell-005-1.png)

The black arrow ends on a crossing of the moved grid: 2 lines along blue, 3 along orange. The address of the point did not change, the grid did.

## Check

The rule for a matrix times a vector, rows by columns, gives the same numbers:

```matlab
fprintf('first:  %d\n', A(1, 1) * 2 + A(1, 2) * 3)
fprintf('second: %d\n', A(2, 1) * 2 + A(2, 2) * 3)
check(isequal(A * [2; 3], [1; 5]), 'A (2, 3) = (1, 5)')
```

```text
first:  1
second: 5
```

### Answer

The point $(2, 3)$ goes to $(1, 5)$: two of the first column plus three of the second.

## Limits

This reading works for **linear** movements only: the origin stays where it is and grid lines stay straight and evenly spaced. A translation moves the origin, so no 2×2 matrix does it (2.9).

## Exercises

1. Write the matrix that sends $e_1$ to $(0, 1)$ and $e_2$ to $(-1, 0)$. What movement is it?
2. A movement sends $e_1$ to $(1, 0)$ and $e_2$ to $(1, 1)$. Where does $(0, 2)$ go?
3. A matrix has two equal columns. What happens to the grid?

### Solutions

1. $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$: a turn of 90 degrees, counterclockwise.
2. $0\cdot(1,0) + 2\cdot(1,1) = (2, 2)$.
3. Both basis arrows land on the same arrow, so the whole plane is flattened onto one line (or onto the origin, if the column is zero).

## Summary

- A matrix is a movement of space.
- Its columns are the images of the basis arrows.
- $Av$ is the combination of the columns with the numbers in $v$ as weights.
