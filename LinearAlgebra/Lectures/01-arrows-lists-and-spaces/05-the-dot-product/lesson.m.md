# 1.5 The dot product: angle and shadow

**Question.** What is the angle between $(3, 4)$ and $(4, 3)$, and how long is the shadow of the second on the first?

**You need:** 1.4, the cosine. **You get:** the one product that measures angles and projections.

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
```

```matlab
a = [3 4]; b = [4 3];
shadow = dot(a, b) / dot(a, a) * a;
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';

figure
arrow(a, blue, 'a')
arrow(b, orange, 'b')
plot([b(1) shadow(1)], [b(2) shadow(2)], '--', 'Color', gray, 'LineWidth', 1)
arrow(shadow, black, 'shadow of b on a', [0 0], 3)
grid on, axis equal, xlim([-0.5 6]), ylim([-0.5 5]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The dashed line falls from the tip of $b$ at a right angle onto the line of $a$.

## Equations

$$a \cdot b = a_1 b_1 + a_2 b_2 \tag{1}$$
$$a \cdot b = \lVert a \rVert\,\lVert b \rVert \cos\theta \tag{2}$$

(2) follows from the law of cosines applied to the triangle with sides $a$, $b$ and $a - b$. The shadow of $b$ on the line of $a$ has length $\lVert b\rVert\cos\theta = a\cdot b / \lVert a\rVert$, and as a vector it is

$$\operatorname{proj}_a b = \frac{a \cdot b}{a \cdot a}\, a \tag{3}$$

## Compute

```matlab
ab = dot(a, b);
angle_ab = acosd(ab / (norm(a) * norm(b)));
fprintf('a.b = %d\n', ab)
fprintf('angle = %s degrees\n', num(angle_ab, 2))
fprintf('shadow length = %s, shadow = %s\n', num(ab / norm(a), 2), show(shadow, 2))
```

```text
a.b = 24
angle = 16.26 degrees
shadow length = 4.8, shadow = [2.88 3.84]
```

The sign tells whether two arrows agree:

```matlab
for deg = [0 60 90 120 180]
  u = [cosd(deg) sind(deg)];
  fprintf('%4d degrees: dot with (1, 0) = %s\n', deg, num(dot([1 0], u), 3))
end
```

```text
   0 degrees: dot with (1, 0) = 1
  60 degrees: dot with (1, 0) = 0.5
  90 degrees: dot with (1, 0) = 0
 120 degrees: dot with (1, 0) = -0.5
 180 degrees: dot with (1, 0) = -1
```

## Check

What is left of $b$ after removing the shadow must be at right angles to $a$:

```matlab
rest = b - shadow;
fprintf('rest = %s, a.rest = %s\n', show(rest, 2), num(dot(a, rest), 2))
check(abs(dot(a, rest)) < 1e-12, 'right angle')
```

```text
rest = [1.12 -0.84], a.rest = 0
```

### Answer

$\cos\theta = 24/25$, so $\theta \approx 16.26°$. The shadow is 4.8 long.

## Limits

Near $0°$ and $180°$ the arc cosine loses digits. The formula needs both arrows to be non-zero.

## Exercises

1. Find a vector at right angles to $(2, 5)$.
2. What is the angle between $(1, 0)$ and $(1, 1)$?

### Solutions

1. $(-5, 2)$, or any multiple.
2. $45°$.

## Summary

- Dot product: multiply component by component and add.
- It is zero exactly at right angles, positive below $90°$, negative above.
- It gives the shadow of one arrow on another, the idea behind all projections (9.3).
