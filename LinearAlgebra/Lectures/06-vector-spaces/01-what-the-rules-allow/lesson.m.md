# 6.1 Vector spaces: what the rules allow

**Question.** The points with $x \ge 0$ and $y \ge 0$: are they a vector space?

**You need:** 1.2, 1.3. **You get:** the rules that make "arrows" out of many other things.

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
figure
fill([0 4 4 0], [0 0 4 4], '#2a78d6', 'FaceAlpha', 0.2, 'DisplayName', 'the quadrant'), hold on
arrow([2 1], '#2a78d6', 'v, inside')
arrow([-2 -1], '#eb6834', '(-1) v, outside')
grid on, axis equal, xlim([-4 5]), ylim([-3 4.5]), legend('Location', 'northwest')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

A **vector space** is a set in which we can add two elements and multiply one by a number, staying in the set, with the usual rules:

| Rule | Meaning |
|---|---|
| $u+v = v+u$, $(u+v)+w = u+(v+w)$ | order and brackets of sums |
| $v + 0 = v$, $v + (-v) = 0$ | a zero and opposites |
| $a(u+v) = au+av$, $(a+b)v = av+bv$ | distribution |
| $a(bv) = (ab)v$, $1v = v$ | scaling |

Anything that obeys them is a vector: arrows, lists, polynomials, matrices, sound signals.

## Compute

```matlab
function s = yes_no(value)
  if value, s = 'True'; else, s = 'False'; end
end
function inside = in_quadrant(v)
  inside = v(1) >= 0 && v(2) >= 0;
end

u = [1; 3]; v = [2; 1];
fprintf('u + v inside: %s\n', yes_no(in_quadrant(u + v)))
fprintf('(-1) v inside: %s\n', yes_no(in_quadrant(-v)))
```

```text
u + v inside: True
(-1) v inside: False
```

## Check

```matlab
check(in_quadrant(u + v), 'closed under sums')
check(~in_quadrant(-v), 'not closed under scaling')
disp('not a vector space')
```

```text
not a vector space
```

### Answer

No: sums stay inside, but $-v$ leaves the quadrant.

## Limits

The numbers that multiply can be real or complex; it must be said which. Complex ones are the home of quantum mechanics (18.1).

## Exercises

1. Are the whole numbers in the plane a real vector space?
2. Is $\{0\}$ one?

### Solutions

1. No: $\tfrac12 v$ can leave the set.
2. Yes, the smallest.

## Summary

- Two operations that stay in the set, with the usual rules.
- Everything proved about arrows then holds for all such things.
