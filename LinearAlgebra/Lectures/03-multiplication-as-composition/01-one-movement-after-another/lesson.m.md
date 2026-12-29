# 3.1 One movement after another

**Question.** We shear the plane with $S$ and then turn it by $90°$ with $R$. Is there a single matrix that does both at once?

**You need:** 2.4, 2.5. **You get:** the meaning of the product of two matrices.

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
```

```matlab
S = [1 1; 0 1];
R = [0 -1; 1 0];

function panel(k, M, name)
  subplot(1, 3, k)
  transformed_grid(M, 2)
  arrow(M(:, 1), '#2a78d6'), arrow(M(:, 2), '#eb6834')
  axis equal, xlim([-4.5 4.5]), ylim([-4.5 4.5]), title(name)
end

figure('Position', [100 100 1200 400])
panel(1, eye(2), 'start')
panel(2, S, 'after the shear S')
panel(3, R * S, 'then the turn R')
```

![Figure 1](lesson.m_images/cell-003-1.png)

After both movements the grid is still a grid of equal parallelograms with the origin in place: the result is linear, so it is a matrix.

## Equations

A vector is first moved by $S$, then what comes out is moved by $R$:

$$v \mapsto Sv \mapsto R(Sv) \tag{1}$$

The **product** $RS$ is defined as the single matrix that does the same:

$$(RS)\,v = R(Sv) \quad\text{for every } v \tag{2}$$

The one written on the right acts first.

## Compute

Its columns are where the basis arrows end after both movements:

```matlab
first = R * (S * [1; 0]);
second = R * (S * [0; 1]);
C = [first second];
fprintf('R S =\n%s\n', showm(C))
```

```text
R S =
[ 0  -1 ]
[ 1   1 ]
```

## Check

One step or two, any vector ends in the same place:

```matlab
rng(5)
for i = 1:100
  v = randn(2, 1);
  check(norm(C * v - R * (S * v)) < 1e-12, 'C v = R (S v)')
end
fprintf('%s\n', showm(R * S))
```

```text
[ 0  -1 ]
[ 1   1 ]
```

### Answer

Yes: $RS = \begin{bmatrix}0&-1\\1&1\end{bmatrix}$.

## Limits

The sizes must fit: what comes out of the first map must be something the second accepts. An $m\times n$ times an $n \times p$ is $m \times p$.

## Exercises

1. What is the product of two rotations by $30°$ and $60°$?
2. What is $P P$ for the projection of 2.6?

### Solutions

1. The rotation by $90°$.
2. $P$ itself.

## Summary

- A product of matrices is a composition of movements.
- $AB$: first $B$, then $A$.
- Its columns are where the basis arrows finish.
