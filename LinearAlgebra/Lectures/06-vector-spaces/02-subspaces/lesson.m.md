# 6.2 Subspaces

**Question.** Which of these sets of the plane is a subspace: $x + y = 0$, $x + y = 1$, $xy = 0$?

**You need:** 6.1. **You get:** the test for a space inside a space.

## The picture

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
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
t = linspace(-3, 3);
blue = '#2a78d6'; orange = '#eb6834'; green = '#1b9e5a'; black = '#000000';
figure('Position', [100 100 1200 400])
subplot(1, 3, 1), plot(t, -t, 'Color', blue, 'LineWidth', 2), hold on, arrow([1 -1], black), grid on, axis equal, title('x + y = 0')
subplot(1, 3, 2), plot(t, 1 - t, 'Color', orange, 'LineWidth', 2), hold on, arrow([1 0], black), arrow([2 0], '#8c8c8c', '', [0 0], 1), grid on, axis equal, title('x + y = 1')
subplot(1, 3, 3), plot(t, zeros(size(t)), 'Color', green, 'LineWidth', 2), hold on, plot(zeros(size(t)), t, 'Color', green, 'LineWidth', 2), arrow([2 0], black), arrow([0 2], black), arrow([2 2], orange), grid on, axis equal, title('x y = 0')
```

![Figure 1](lesson.m_images/cell-003-1.png)

In the middle, twice an element leaves the line. On the right, the sum of two elements leaves the cross.

## Equations

A non-empty subset $S$ is a **subspace** when

$$u, v \in S \Rightarrow u + v \in S, \qquad v \in S \Rightarrow a v \in S \tag{1}$$

So it contains $0$. The subspaces of the plane are $\{0\}$, the lines through the origin and the plane; of space, also the planes through the origin.

## Compute

```matlab
function s = yes_no(value)
  if value, s = 'True'; else, s = 'False'; end
end
function result = closed_set(inside, u, v)
  result = inside(u + v) && inside(2 * u) && inside(0 * u);
end

a = closed_set(@(p) p(1) + p(2) == 0, [1 -1], [3 -3]);
b = closed_set(@(p) p(1) + p(2) == 1, [1 0], [0 1]);
c = closed_set(@(p) p(1) * p(2) == 0, [2 0], [0 2]);
fprintf('x+y=0: %s, x+y=1: %s, xy=0: %s\n', yes_no(a), yes_no(b), yes_no(c))
```

```text
x+y=0: True, x+y=1: False, xy=0: False
```

## Check

```matlab
check(a && ~b && ~c, 'only the first')
disp('as the figure says')
```

```text
as the figure says
```

### Answer

Only $x + y = 0$.

## Limits

One counterexample shows that a set is not a subspace. To show that it is one, (1) must hold for all elements, by algebra.

## Exercises

1. Is the intersection of two subspaces a subspace?
2. Is their union?

### Solutions

1. Yes.
2. Only when one contains the other.

## Summary

- Subspace: closed under sums and multiples.
- It passes through the origin and is flat.
