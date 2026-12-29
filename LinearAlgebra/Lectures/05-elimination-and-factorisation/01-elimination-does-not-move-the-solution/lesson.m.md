# 5.1 Elimination does not move the solution

**Question.** We replace the equation $x + y = 5$ by itself minus half of $2x - y = 1$. The line changes. Does the solution?

**You need:** 4.1. **You get:** why elimination is allowed.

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
```

```matlab
t = linspace(-1, 5);

figure
plot(t, 2 * t - 1, 'Color', '#2a78d6', 'LineWidth', 2.5, 'DisplayName', '2x - y = 1'), hold on
for k = [0 -0.2 -0.35]
  plot(t, (5 + k * 1 - (1 + k * 2) * t) / (1 - k), 'Color', '#cccccc', 'LineWidth', 1)
end
plot(t, 5 - t, 'Color', '#eb6834', 'LineWidth', 1.5, 'DisplayName', 'x + y = 5')
plot(t, 3 * ones(size(t)), 'Color', '#1b9e5a', 'LineWidth', 2.5, 'DisplayName', '1.5 y = 4.5')
plot(2, 3, 'o', 'Color', '#000000', 'MarkerSize', 9)
grid on, xlim([-1 5]), ylim([-1 7]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

Adding a multiple of the blue equation to the orange one swings the orange line **around the common point**. When the $x$ has gone, the line is horizontal and shows $y$ at once.

## Equations

If $(x, y)$ satisfies both $E_1$ and $E_2$, it satisfies $E_2 + k E_1$. And we can go back, by subtracting $k E_1$. So

$$\{E_1, E_2\} \quad\text{and}\quad \{E_1,\; E_2 + kE_1\} \tag{1}$$

have **the same solutions**. With $k = -\tfrac12$:

$$\tfrac32\, y = \tfrac92 \tag{2}$$

## Compute

```matlab
e1 = [2 -1 1]; e2 = [1 1 5];
k = -e2(1) / e1(1);
e3 = e2 + k * e1;
fprintf('k = %s, new equation: %s\n', num(k), show(e3, 2))
y = e3(3) / e3(2); x = (e1(3) - e1(2) * y) / e1(1);
fprintf('y = %s, x = %s\n', num(y), num(x))
```

```text
k = -0.5, new equation: [0 1.5 4.5]
y = 3, x = 2
```

## Check

```matlab
check(x == 2 && y == 3, '(2, 3)')
again = e3 - k * e1;
fprintf('back again: %s\n', show(again, 2))
check(isequal(again, e2), 'the step is reversible')
```

```text
back again: [1 1 5]
```

### Answer

No: the solution stays $(2, 3)$.

## Limits

Multiplying an equation by zero is not reversible and can add solutions. Every step of elimination must be one that can be undone.

## Exercises

1. Name the three reversible steps.
2. Does the column picture stay the same too?

### Solutions

1. Add a multiple of one equation to another, exchange two, multiply one by a non-zero number.
2. No: the columns and $b$ change. Their weights do not.

## Summary

- Elimination replaces equations by equivalent ones.
- Geometrically, lines and planes swing around the solution.
