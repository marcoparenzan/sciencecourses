# 1.3 Linear combinations: what two arrows can reach

**Question.** A crane can move only along $a = (2, 1)$ and along $b = (1, 3)$, as far as it likes, forwards or backwards. Can it reach $(5, 10)$?

**You need:** 1.2. **You get:** linear combinations, and what set of places they fill.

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
a = [2 1]; b = [1 3];
blue = '#2a78d6'; orange = '#eb6834'; gray = '#8c8c8c'; black = '#000000';

figure
[i, k] = meshgrid(-4:4, -4:4);
px = i(:) * a(1) + k(:) * b(1);
py = i(:) * a(2) + k(:) * b(2);
plot(px, py, 'o', 'Color', gray, 'MarkerSize', 4), hold on
arrow(a, blue, 'a'), arrow(b, orange, 'b')
plot(5, 10, 'o', 'Color', black, 'MarkerSize', 9, 'DisplayName', 'target')
axis equal, xlim([-6 10]), ylim([-4 12]), legend('Location', 'southeast')
```

![Figure 1](lesson.m_images/cell-003-1.png)

The grey points are the combinations with whole weights. With all real weights they fill the whole plane.

## Equations

A **linear combination** of $a$ and $b$ is

$$x\,a + y\,b \tag{1}$$

with any numbers $x, y$. Reaching the target means

$$\begin{aligned} 2x + y &= 5 \\ x + 3y &= 10 \end{aligned} \tag{2}$$

## Compute

```matlab
w = [a' b'] \ [5; 10];
fprintf('weights: %s\n', show(w, 4))
```

```text
weights: [1 3]
```

Now two arrows on one line, $a$ and $c = (4, 2) = 2a$:

```matlab
c = [4 2];
[x, y] = meshgrid(-2:0.5:2, -1:0.25:1);
qx = x(:) * a(1) + y(:) * c(1);
qy = x(:) * a(2) + y(:) * c(2);
figure
plot(qx, qy, 'o', 'Color', gray, 'MarkerSize', 4), hold on
arrow(c, orange, 'c = 2a'), arrow(a, blue, 'a')
axis equal, grid on, legend('Location', 'northwest'), title('dependent arrows fill only a line')
fprintf('rank of [a b] = %d\n', rank([a' b']))
fprintf('rank of [a c] = %d\n', rank([a' c']))
```

```text
rank of [a b] = 2
rank of [a c] = 1
```

![Figure 2](lesson.m_images/cell-007-1.png)

## Check

```matlab
reached = w(1) * a + w(2) * b;
fprintf('%s\n', show(reached, 4))
check(abs(reached(1) - 5) < 1e-12 && abs(reached(2) - 10) < 1e-12, 'target reached')
```

```text
[5 10]
```

### Answer

Yes: once along $a$ and three times along $b$.

## Limits

Two arrows fill the plane only when neither is a multiple of the other. In space, two arrows never fill everything: their combinations are at most a plane (6.3).

## Exercises

1. Reach $(3, 4)$ with $a$ and $b$.
2. Do $(1, 0)$, $(0, 1)$, $(1, 1)$ give more than the first two?

### Solutions

1. $x = 1$, $y = 1$.
2. No: the third is the sum of the first two.

## Summary

- $x a + y b$ is a linear combination.
- Two arrows on different lines reach every point of the plane, in one way.
- Two arrows on one line reach only that line.
