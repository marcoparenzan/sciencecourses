# 1.4 Length and distance

**Question.** How far is it from $(1, 2)$ to $(7, 10)$, in a straight line and along streets that run east and north?

**You need:** Pythagoras' theorem, 1.2. **You get:** the norm of a vector, and that there is more than one.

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
p = [1 2]; q = [7 10];
d = q - p;
blue = '#2a78d6'; orange = '#eb6834'; green = '#1b9e5a'; gray = '#8c8c8c'; black = '#000000';

figure
arrow(d, black, 'q - p', p)
plot([p(1) q(1) q(1)], [p(2) p(2) q(2)], 'Color', orange, 'LineWidth', 2, 'DisplayName', 'along the streets')
plot([p(1) q(1)], [p(2) q(2)], 'o', 'Color', gray)
grid on, axis equal, xlim([0 9]), ylim([1 11]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

The length, or **norm**, of $v$ is the hypotenuse of its components:

$$\lVert v \rVert = \sqrt{v_1^2 + v_2^2} \tag{1}$$

The distance of two points is $\lVert q - p \rVert$. Scaling scales the length, $\lVert t v \rVert = \lvert t \rvert\,\lVert v \rVert$, and $v / \lVert v \rVert$ has length 1: a **unit vector**, pure direction.

Along the streets we add the absolute values instead:

$$\lVert v \rVert_1 = \lvert v_1\rvert + \lvert v_2 \rvert \tag{2}$$

## Compute

```matlab
straight = norm(d);
streets = sum(abs(d));
unit = d / straight;
fprintf('straight %s, streets %s\n', num(straight, 2), num(streets, 2))
fprintf('unit vector %s\n', show(unit, 2))
```

```text
straight 10, streets 14
unit vector [0.6 0.8]
```

The points at distance 1 from the origin depend on the norm:

```matlab
t = linspace(0, 2*pi, 400);
figure
plot(cos(t), sin(t), 'Color', blue, 'LineWidth', 2, 'DisplayName', 'straight'), hold on
plot([1 0 -1 0 1], [0 1 0 -1 0], 'Color', orange, 'LineWidth', 2, 'DisplayName', 'streets')
plot([1 -1 -1 1 1], [1 1 -1 -1 1], 'Color', green, 'LineWidth', 2, 'DisplayName', 'largest component')
grid on, axis equal, xlim([-1.5 2.8]), ylim([-1.5 1.5]), legend('Location', 'northeast'), title('three unit circles')
```

![Figure 2](lesson.m_images/cell-007-1.png)

## Check

```matlab
check(abs(norm(unit) - 1) < 1e-12, 'unit length')
check(straight <= streets, 'the straight line is the shortest')
fprintf('%s\n', show(unit * straight, 2))
```

```text
[6 8]
```

### Answer

10 in a straight line, 14 along the streets.

## Limits

Lengths need the same unit on both axes. A "distance" between a list of an age in years and an income in euro has no meaning until the units are chosen (22.2).

## Exercises

1. What is the length of $(2, -3, 6)$?
2. Give the unit vector along $(0, -5)$.

### Solutions

1. $\sqrt{4 + 9 + 36} = 7$.
2. $(0, -1)$.

## Summary

- The norm is the length of the arrow; distance is the norm of the difference.
- Dividing by the norm leaves the direction.
- Other norms measure length in other ways and draw other unit circles.
