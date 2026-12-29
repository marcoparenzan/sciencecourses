# 4.1 The row picture: where lines meet

**Question.** Which numbers $x$ and $y$ satisfy both $2x - y = 1$ and $x + y = 5$?

**You need:** the equation of a line, the dot product (1.5). **You get:** the first of the two pictures of a linear system: every equation is a line, and the solution is where the lines meet.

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
x = linspace(-1, 5);

figure
plot(x, 2 * x - 1, 'Color', '#2a78d6', 'LineWidth', 2, 'DisplayName', '2x - y = 1'), hold on
plot(x, 5 - x, 'Color', '#eb6834', 'LineWidth', 2, 'DisplayName', 'x + y = 5')
plot(2, 3, 'o', 'Color', '#000000', 'MarkerSize', 9, 'DisplayName', 'both')
grid on, axis equal, xlim([-1 5]), ylim([-1 7]), legend('Location', 'northwest')
xlabel('x'), ylabel('y')
```

![Figure 1](lesson.m_images/cell-003-1.png)

| Symbol | Meaning |
|---|---|
| $(x, y)$ | one point of the plane: a candidate solution |
| one equation | the set of the points that satisfy it: a line |
| $a = (a_1, a_2)$ | the coefficients of one equation: a **row** |

## Equations

$$\begin{aligned} 2x - y &= 1 \\ x + y &= 5 \end{aligned} \tag{1}$$

Each row is a dot product of the coefficients with the unknown point $p = (x, y)$:

$$a \cdot p = b \tag{2}$$

The points that satisfy (2) form a line **at right angles to** $a$: moving from one solution $p$ to another $p'$ gives $a \cdot (p' - p) = 0$.

Adding the two equations removes $y$: $3x = 6$, so $x = 2$, and then $y = 5 - x = 3$.

## Compute

Draw each row of coefficients as an arrow, starting at the solution, over its own line:

```matlab
figure
plot(x, 2 * x - 1, 'Color', '#2a78d6', 'LineWidth', 1.5), hold on
plot(x, 5 - x, 'Color', '#eb6834', 'LineWidth', 1.5)
arrow([2 -1], '#2a78d6', 'row 1: (2, -1)', [2 3])
arrow([1 1], '#eb6834', 'row 2: (1, 1)', [2 3])
grid on, axis equal, xlim([-1 6]), ylim([0 6]), legend('Location', 'northwest')

A = [2 -1;
     1  1];
b = [1; 5];
p = A \ b;
fprintf('solution: %s\n', show(p, 4))
```

```text
solution: [2 3]
```

![Figure 2](lesson.m_images/cell-005-1.png)

Each arrow is at right angles to the line of its own colour.

## Check

Put the solution back into both equations:

```matlab
for i = 1:2
  fprintf('row %d: %s should be %d\n', i, num(A(i, :) * p), b(i))
end
check(norm(A * p - b) < 1e-12, 'A p = b')
```

```text
row 1: 1 should be 1
row 2: 5 should be 5
```

### Answer

$x = 2$ and $y = 3$: the only point on both lines.

## Limits

Two lines need not meet in one point. Parallel lines never meet, and the system has no solution. Two equations of the same line meet everywhere, and there are infinitely many (4.4). Lines that are almost parallel meet, but the meeting point moves a lot when a number changes a little (4.8).

## Exercises

1. Where do $x + 2y = 4$ and $x - y = 1$ meet?
2. Change the second equation of (1) so that there is no solution.
3. Which arrow is at right angles to the line $3x - 4y = 12$?

### Solutions

1. Subtracting, $3y = 3$: $y = 1$, $x = 2$.
2. Any line parallel to the first, such as $2x - y = 4$.
3. $(3, -4)$, the row of its coefficients.

## Summary

- One equation in two unknowns is a line.
- Its coefficients are an arrow at right angles to the line.
- Solving the system is finding the common point.
- The same numbers have a second picture, by columns (4.2).
