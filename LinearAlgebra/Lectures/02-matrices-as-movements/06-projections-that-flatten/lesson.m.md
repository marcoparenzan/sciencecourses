# 2.6 Projections that flatten

**Question.** The sun shines at right angles onto the line $y = x$. Where is the shadow of the point $(3, 1)$?

**You need:** 1.5, 2.1. **You get:** a matrix that loses information, and recognises itself when repeated.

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
P = [0.5 0.5; 0.5 0.5];
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';

figure
plot([-3 4], [-3 4], '--', 'Color', black, 'LineWidth', 1, 'DisplayName', 'y = x'), hold on
rng(4)
for i = 1:25
  v = [6 * rand - 2; 6 * rand - 2];
  s = P * v;
  plot([v(1) s(1)], [v(2) s(2)], 'Color', gray, 'LineWidth', 0.8)
  plot(v(1), v(2), 'o', 'Color', gray, 'MarkerSize', 4)
end
arrow([3 1], orange, '(3, 1)')
arrow(P * [3; 1], blue, 'shadow', [0 0], 3)
axis equal, xlim([-3 5]), ylim([-3 5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Every point falls onto the line. The plane becomes a line.

## Equations

With $u$ a unit vector along the line, the shadow is $(u\cdot v)\,u$ (1.5). Its columns are the shadows of the basis arrows:

$$P = \begin{bmatrix} u_1 u_1 & u_1 u_2 \\ u_2 u_1 & u_2 u_2 \end{bmatrix} \tag{1}$$

For $y = x$, $u = (1,1)/\sqrt2$ and every entry is $1/2$. A point already on the line does not move, so

$$P^2 = P \tag{2}$$

## Compute

```matlab
fprintf('shadow of (3, 1): %s\n', show(P * [3; 1]))
fprintf('P P =\n%s\n', showm(P * P))
fprintf('sent to zero:\n%s\n', showm(special_solutions(P)))
fprintf('rank %d, determinant %s\n', rank(P), num(det(P)))
```

```text
shadow of (3, 1): [2.0000 2.0000]
P P =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
sent to zero:
[ -1 ]
[  1 ]
rank 1, determinant 0
```

## Check

Many points share one shadow, so no matrix can undo the projection:

```matlab
points = [3 1; 1 3; 2 2; 4 0];
for k = 1:4
  v = points(k, :)';
  fprintf('%s -> %s\n', show(v), show(P * v))
end
check(isequal(P * [3; 1], P * [1; 3]), 'two points, one shadow')
```

```text
[3.0000 1.0000] -> [2.0000 2.0000]
[1.0000 3.0000] -> [2.0000 2.0000]
[2.0000 2.0000] -> [2.0000 2.0000]
[4.0000 0.0000] -> [2.0000 2.0000]
```

### Answer

At $(2, 2)$.

## Limits

This is the **perpendicular** projection. Oblique projections also satisfy $P^2 = P$, along slanted rays (9.5 tells them apart).

## Exercises

1. Write the projection onto the $x$ axis.
2. What does it send to zero?

### Solutions

1. $\begin{bmatrix}1&0\\0&0\end{bmatrix}$.
2. The whole $y$ axis.

## Summary

- A projection flattens space onto a smaller set.
- Doing it twice changes nothing: $P^2 = P$.
- It cannot be inverted.
