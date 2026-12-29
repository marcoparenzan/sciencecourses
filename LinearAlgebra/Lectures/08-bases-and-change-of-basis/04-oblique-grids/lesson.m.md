# 8.4 Oblique grids in the plane

**Question.** With $b_1 = (1,0)$ and $b_2 = (1,1)$, what are the coordinates of $(3, 2)$? Are they the shadows on the two arrows?

**You need:** 1.5, 8.1. **You get:** how to read coordinates on a slanted grid.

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
B = [1 1; 0 1];
v = [3; 2];
c = B \ v;

figure
transformed_grid(B, 4, '#d0d0d0')
arrow(B(:, 1), '#2a78d6', 'b1'), arrow(B(:, 2), '#eb6834', 'b2')
arrow(v, '#000000', 'v')
plot([v(1) c(1)], [v(2) 0], '--', 'Color', '#eb6834', 'LineWidth', 1.5)
plot([v(1) c(2)], [v(2) c(2)], '--', 'Color', '#2a78d6', 'LineWidth', 1.5)
axis equal, xlim([-1 5]), ylim([-1 4]), legend('Location', 'northwest')
fprintf('coordinates: %s\n', show(c, 2))
```

```text
coordinates: [1 2]
```

![Figure 1](lesson.m_images/cell-003-1.png)

To read a coordinate, go from the tip **parallel to the other arrow**, not at right angles.

## Equations

The rows $r_1, r_2$ of $B^{-1}$ read one coordinate each:

$$c_i = r_i \cdot v, \qquad r_i \cdot b_j = \begin{cases}1 & i = j\\0 & i\neq j\end{cases} \tag{1}$$

So $r_1$ is at right angles to $b_2$, and $r_2$ to $b_1$. They form the **dual basis**.

## Compute

```matlab
Bi = inv(B);
r1 = Bi(1, :); r2 = Bi(2, :);
fprintf('r1 = %s, r2 = %s\n', show(r1, 2), show(r2, 2))
fprintf('r1.v = %s, r2.v = %s\n', num(r1 * v), num(r2 * v))
shadow1 = dot(v, B(:, 1)) / dot(B(:, 1), B(:, 1));
shadow2 = dot(v, B(:, 2)) / dot(B(:, 2), B(:, 2));
fprintf('shadows: %s, %s\n', num(shadow1, 2), num(shadow2, 2))
```

```text
r1 = [1 -1], r2 = [0 1]
r1.v = 1, r2.v = 2
shadows: 3, 2.5
```

## Check

```matlab
rebuilt = c(1) * B(:, 1) + c(2) * B(:, 2);
from_shadows = shadow1 * B(:, 1) + shadow2 * B(:, 2);
fprintf('with coordinates %s, with shadows %s\n', show(rebuilt, 2), show(from_shadows, 2))
check(isequal(rebuilt, v), 'coordinates rebuild v')
check(norm(from_shadows - v) > 1, 'shadows do not')
```

```text
with coordinates [3 2], with shadows [5.5 2.5]
```

### Answer

The coordinates are $(1, 2)$. The shadows are 3 and 2.5: not the same, and they do not rebuild the arrow.

## Limits

Shadows and coordinates coincide when the basis arrows have length 1 and are at right angles (10.1). That is why such bases are loved.

## Exercises

1. Which vectors have first coordinate 0 in this basis?
2. What is the dual of the standard basis?

### Solutions

1. The multiples of $b_2$.
2. Itself.

## Summary

- Coordinates are read parallel to the other axis.
- The rows of $B^{-1}$ compute them.
- Only for orthonormal bases are they dot products with the basis itself.
