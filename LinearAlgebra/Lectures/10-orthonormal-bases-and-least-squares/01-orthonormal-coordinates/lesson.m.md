# 10.1 Why orthonormal coordinates are free

**Question.** What are the coordinates of $(5,10)$ in the basis $(0.6, 0.8)$, $(-0.8, 0.6)$?

**You need:** 8.4, 9.3. **You get:** coordinates without solving a system.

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
q1 = [0.6; 0.8]; q2 = [-0.8; 0.6]; v = [5; 10];
c1 = dot(q1, v); c2 = dot(q2, v);
figure
transformed_grid([q1 q2], 12, '#dddddd')
arrow(c1 * q1, '#2a78d6', 'c1 q1')
arrow(c2 * q2, '#eb6834', 'c2 q2', c1 * q1)
arrow(v, '#000000', 'v')
axis equal, xlim([-3 10]), ylim([-1 12]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The basis is **orthonormal** when $q_i \cdot q_j$ is 1 for $i = j$ and 0 otherwise. Taking the product of $v = \sum c_i q_i$ with $q_j$:

$$c_j = q_j \cdot v, \qquad v = \sum_j (q_j\cdot v)\,q_j \tag{1}$$

and the length is read from the coordinates: $\lVert v\rVert^2 = \sum c_j^2$.

## Compute

```matlab
fprintf('c1 = %s, c2 = %s\n', num(c1), num(c2))
fprintf('|v|^2 = %s, c1^2 + c2^2 = %s\n', num(dot(v, v)), num(c1 * c1 + c2 * c2))
```

```text
c1 = 11, c2 = 2
|v|^2 = 125, c1^2 + c2^2 = 125
```

## Check

```matlab
solved = [q1 q2] \ v;
fprintf('by solving the system: %s\n', show(solved, 4))
check(abs(c1 - 11) < 1e-12 && abs(c2 - 2) < 1e-12, '(11, 2)')
check(norm(solved - [c1; c2]) < 1e-12, 'same')
```

```text
by solving the system: [11 2]
```

### Answer

$(11, 2)$: two dot products.

## Limits

The shortcut (1) is **wrong** for a basis that is not orthonormal (8.4).

## Exercises

1. What if the basis is orthogonal but not of length 1?
2. Coordinates of $q_1$?

### Solutions

1. $c_j = q_j\cdot v / q_j\cdot q_j$.
2. $(1, 0)$.

## Summary

- Orthonormal: coordinates are dot products.
- Lengths are preserved.
