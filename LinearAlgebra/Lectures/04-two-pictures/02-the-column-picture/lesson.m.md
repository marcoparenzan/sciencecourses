# 4.2 The column picture: how much of each arrow

**Question.** We have two arrows, $(2, 1)$ and $(-1, 1)$. How much of each must we take to arrive exactly at $(1, 5)$?

**You need:** linear combinations (1.3), the columns of a matrix (2.1), the row picture (4.1). **You get:** the second picture of a linear system, the one that still works in a thousand dimensions.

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
a1 = [2; 1]; a2 = [-1; 1]; b = [1; 5];

figure
arrow(a1, '#2a78d6', 'column 1')
arrow(a2, '#eb6834', 'column 2')
arrow(b, '#000000', 'b')
grid on, axis equal, xlim([-4 6]), ylim([-1 6]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

| Symbol | Meaning |
|---|---|
| $a_1, a_2$ | the columns of $A$: two arrows we may stretch |
| $x, y$ | how much of each: the unknowns |
| $b$ | the target |

## Equations

The two equations of 4.1 are one equation between arrows:

$$x \begin{bmatrix}2\\1\end{bmatrix} + y \begin{bmatrix}-1\\1\end{bmatrix} = \begin{bmatrix}1\\5\end{bmatrix} \tag{1}$$

Read it line by line and you get $2x - y = 1$ and $x + y = 5$ again. In short:

$$x\,a_1 + y\,a_2 = b \quad\Longleftrightarrow\quad A \begin{bmatrix}x\\y\end{bmatrix} = b \tag{2}$$

**Solving $Ax = b$ is finding the combination of the columns that gives $b$.**

## Compute

```matlab
A = [a1 a2];
c = A \ b;
fprintf('A =\n%s\n', showm(A))
fprintf('weights: %s\n', show(c, 4))

figure
transformed_grid(A, 4, '#d0d0d0')
first = c(1) * a1;
arrow(first, '#2a78d6', '2 × column 1')
arrow(c(2) * a2, '#eb6834', '3 × column 2', first)
arrow(b, '#000000', 'b')
axis equal, xlim([-3 6]), ylim([-1 7]), legend('Location', 'northwest')
```

```text
A =
[ 2  -1 ]
[ 1   1 ]
weights: [2 3]
```

![Figure 2](lesson.m_images/cell-005-1.png)

The columns draw a slanted grid. The solution is the address of $b$ on that grid: 2 along blue, 3 along orange. The picture is the one of lesson 2.1, read backwards: there we knew the address and looked for the point.

## Check

Without solving again, add the two stretched arrows:

```matlab
total = 2 * a1 + 3 * a2;
fprintf('2 a1 + 3 a2 = %s\n', show(total, 4))
check(norm(total - b) < 1e-12, 'the combination reaches b')
```

```text
2 a1 + 3 a2 = [1 5]
```

### Answer

Two of the first arrow and three of the second: the same $x = 2$, $y = 3$ that the lines of 4.1 gave as a meeting point.

## Limits

If the two columns lie on one line, their combinations fill only that line. Then $b$ is reachable only when it is on the line, and in that case in infinitely many ways (4.5). The column space (7.1) is this idea in general.

## Exercises

1. Write $(3, 3)$ as a combination of $(1, 0)$ and $(1, 1)$.
2. For which numbers $t$ can $(t, 6)$ be reached with the columns $(1, 2)$ and $(2, 4)$?
3. What are the weights when $b$ equals the second column?

### Solutions

1. $0\cdot(1,0) + 3\cdot(1,1)$.
2. Both columns are on the line of $(1, 2)$, so only $t = 3$.
3. $x = 0$, $y = 1$.

## Summary

- A system is one equation between arrows.
- The unknowns are the weights of the columns.
- A solution exists when $b$ is a combination of the columns.
