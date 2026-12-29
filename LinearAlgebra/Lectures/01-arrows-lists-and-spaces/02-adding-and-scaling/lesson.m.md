# 1.2 Adding arrows and scaling them

**Question.** A boat moves $(3, 1)$ km per hour through the water, and the water moves $(1, 2)$. Where is the boat after one hour, and after half an hour?

**You need:** 1.1. **You get:** the two operations on which all of linear algebra is built.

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
a = [3 1]; b = [1 2];
total = a + b;
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';

figure
arrow(a, blue, 'a: the boat')
arrow(b, orange, 'then b: the water', a)
arrow(b, orange, '', [0 0], 1)
arrow(a, blue, '', b, 1)
arrow(total, black, 'a + b')
grid on, axis equal, xlim([-1 6]), ylim([-1 4]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Head to tail, in either order, we arrive at the same place: the two paths are the sides of a parallelogram.

## Equations

$$a + b = \begin{bmatrix} a_1 + b_1 \\ a_2 + b_2 \end{bmatrix}, \qquad t\,a = \begin{bmatrix} t a_1 \\ t a_2 \end{bmatrix} \tag{1}$$

The number $t$ is a **scalar**: it stretches ($t > 1$), shrinks ($0 < t < 1$) or reverses ($t < 0$) the arrow. Subtraction is $a - b = a + (-1)\,b$.

## Compute

```matlab
half = 0.5 * total;
fprintf('after 1 h:   %s\n', show(total, 2))
fprintf('after 1/2 h: %s\n', show(half, 2))

figure
for t = [2 1 0.5 -1]
  if t < 0, color = orange; else, color = blue; end
  if t == 1, width = 3; else, width = 1; end
  arrow(t * total, color, '', [0 0], width)
end
plot([2*total(1) -total(1)], [2*total(2) -total(2)], '--', 'Color', gray, 'LineWidth', 1)
grid on, axis equal, title('multiples of a + b lie on one line')
```

```text
after 1 h:   [4 3]
after 1/2 h: [2 1.5]
```

![Figure 2](lesson.m_images/cell-005-1.png)

## Check

Order does not matter, and scaling a sum is summing the scaled arrows:

```matlab
check(isequal(a + b, b + a), 'a + b = b + a')
left = 0.5 * total;
right = 0.5 * a + 0.5 * b;
fprintf('%s = %s\n', show(left, 2), show(right, 2))
check(isequal(left, right), 't (a + b) = t a + t b')
```

```text
[2 1.5] = [2 1.5]
```

### Answer

After one hour at $(4, 3)$, after half an hour at $(2, 1.5)$.

## Limits

Velocities add like this at everyday speeds, not near the speed of light. Some things with a size and a direction do not add at all: rotations of a body in space depend on the order (2.8, 3.4).

## Exercises

1. Compute $2(1, -1) - 3(0, 2)$.
2. Which $b$ gives $(3, 1) + b = (0, 0)$?

### Solutions

1. $(2, -8)$.
2. $(-3, -1)$, the reversed arrow.

## Summary

- Sum: head to tail. Scaling: stretch along the same line.
- All multiples of one arrow fill a line through the origin.
