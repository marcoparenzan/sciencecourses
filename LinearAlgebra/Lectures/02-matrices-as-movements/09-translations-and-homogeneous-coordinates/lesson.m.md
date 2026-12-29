# 2.9 Translations and homogeneous coordinates

**Question.** Turn the point $(3, 1)$ by $90°$ about the point $(2, 1)$, not about the origin. Can one matrix do it?

**You need:** 2.2, 2.4. **You get:** the trick that turns translations into matrices, used by all computer graphics.

## The picture

A translation is not linear: it moves the origin. But put the plane at height 1 in space. A **shear** of space slides that level sideways:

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
```

```matlab
T = [1 0 2; 0 1 1; 0 0 1];
square = [0 0 1; 1 0 1; 1 1 1; 0 1 1; 0 0 1];
blue = '#2a78d6'; gray = '#8c8c8c'; black = '#000000';

figure('Position', [100 100 700 600])
space(2.5, 18, -70)
plot3(square(:, 1), square(:, 2), square(:, 3), 'Color', gray, 'LineWidth', 2, 'DisplayName', 'on the level z = 1')
moved = square * T';
plot3(moved(:, 1), moved(:, 2), moved(:, 3), 'Color', blue, 'LineWidth', 2, 'DisplayName', 'after the shear')
for k = 1:5
  p = square(k, :);
  plot3([0 p(1)], [0 p(2)], [0 p(3)], 'Color', '#cccccc', 'LineWidth', 0.8)
end
plot3(0, 0, 0, 'o', 'Color', black)
legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A point $(x, y)$ is written $(x, y, 1)$: **homogeneous coordinates**. Then

$$\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix} = \begin{bmatrix}x + t_x\\y + t_y\\1\end{bmatrix} \tag{1}$$

To turn about $c$: bring $c$ to the origin, turn, bring it back:

$$M = T(c)\;R(\theta)\;T(-c) \tag{2}$$

read from right to left.

## Compute

```matlab
function S = shift(x, y), S = [1 0 x; 0 1 y; 0 0 1]; end
turn = [0 -1 0; 1 0 0; 0 0 1];
M = shift(2, 1) * (turn * shift(-2, -1));
fprintf('%s\n', showm(M))
q = M * [3; 1; 1];
fprintf('(3, 1) goes to %s\n', show(q))

figure
plot(2, 1, 'o', 'Color', black, 'DisplayName', 'centre'), hold on
arrow([1 0], blue, 'before', [2 1])
arrow([q(1) - 2, q(2) - 1], '#eb6834', 'after', [2 1])
axis equal, grid on, xlim([0 4]), ylim([0 3]), legend('Location', 'northwest')
```

```text
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2.0000 2.0000 1.0000]
```

![Figure 2](lesson.m_images/cell-005-1.png)

## Check

The centre does not move, and the distance to it is kept:

```matlab
fprintf('centre goes to %s\n', show(M * [2; 1; 1]))
check(isequal(M * [2; 1; 1], [2; 1; 1]), 'centre fixed')
check(isequal(q, [2; 2; 1]), '(2, 2)')
```

```text
centre goes to [2.0000 1.0000 1.0000]
```

### Answer

Yes: one 3×3 matrix. The point goes to $(2, 2)$.

## Limits

The price is one extra coordinate. In space we use 4×4 matrices, and the same extra coordinate then also gives perspective.

## Exercises

1. What is the inverse of $T(t_x, t_y)$?
2. Is the matrix $M$ a rotation of the plane in the sense of 2.4?

### Solutions

1. $T(-t_x, -t_y)$.
2. No: it does not keep the origin. It is a rotation followed by a translation.

## Summary

- A translation is a shear one dimension higher.
- Append a 1 to the point; put the shift in the last column.
- Any rigid movement is then one matrix, and they multiply.
