# 1.1 A vector three ways: arrow, list, point

**Question.** A drone flies 3 km east and 4 km north. Is this "a vector" a drawing, a pair of numbers or a place?

**You need:** the Cartesian plane. **You get:** the three readings of a vector, and when each is useful.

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
v = [3 4];
blue = '#2a78d6'; orange = '#eb6834'; green = '#1b9e5a'; black = '#000000';

figure
arrow(v, blue, 'from the origin')
arrow([3 4], orange, 'from (2, -1)', [2 -1])
arrow([3 4], green, 'from (-4, 1)', [-4 1])
plot(3, 4, 'o', 'Color', black, 'DisplayName', 'the point (3, 4)')
grid on, axis equal, xlim([-5 7]), ylim([-2 6]), legend('Location', 'southwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The three arrows have the same length and direction: they are **the same vector**.

| Reading | What it is | Good for |
|---|---|---|
| arrow | a length and a direction, anywhere | movements, forces, velocities |
| list | $(3, 4)$ | computing |
| point | the tip of the arrow that starts at the origin | pictures of sets: lines, planes |

## Equations

$$v = \begin{bmatrix} 3 \\ 4 \end{bmatrix} \tag{1}$$

The first number is the step to the right, the second the step up. From a start point $p$ the arrow ends at

$$q = p + v \tag{2}$$

so the vector between two points is their difference, $v = q - p$.

## Compute

```matlab
start = [2 -1]; stop = [5 3];
between = stop - start;
fprintf('end - start = %s\n', show(between, 2))
```

```text
end - start = [3 4]
```

## Check

Every one of the three arrows must give the same difference:

```matlab
starts = [0 0; 2 -1; -4 1];
for k = 1:3
  p = starts(k, :);
  q = p + v;
  d = q - p;
  fprintf('from %s to %s: %s\n', show(p, 0), show(q, 0), show(d, 0))
  check(isequal(d, v), 'same vector')
end
```

```text
from [0 0] to [3 4]: [3 4]
from [2 -1] to [5 3]: [3 4]
from [-4 1] to [-1 5]: [3 4]
```

### Answer

All three. The list $(3, 4)$ describes the arrow "3 east, 4 north"; drawn from the drone's base it also marks the place where the drone arrives.

## Limits

A point and a vector are not the same thing: adding two places (Rome plus Milan) has no meaning, while adding two movements does. The list looks the same, so we have to remember what it stands for. And the numbers depend on the chosen axes (8.1).

## Exercises

1. What vector leads from $(1, 1)$ to $(-2, 5)$?
2. Where does that vector end if it starts at $(4, 0)$?

### Solutions

1. $(-3, 4)$.
2. $(1, 4)$.

## Summary

- A vector is an arrow, a list and, from the origin, a point.
- Arrows with the same length and direction are equal.
- End minus start gives the vector.
