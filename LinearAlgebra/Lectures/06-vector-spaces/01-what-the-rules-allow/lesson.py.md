# 6.1 Vector spaces: what the rules allow

**Question.** The points with $x \ge 0$ and $y \ge 0$: are they a vector space?

**You need:** 1.2, 1.3. **You get:** the rules that make "arrows" out of many other things.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
plt.figure()
plt.fill([0, 4, 4, 0], [0, 0, 4, 4], color=BLUE, alpha=0.2, label='the quadrant')
arrow((2, 1), BLUE, label='v, inside')
arrow((-2, -1), ORANGE, label='(-1) v, outside')
plt.grid(True); plt.axis('equal'); plt.xlim(-4, 5); plt.ylim(-3, 4.5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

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

```python
def in_quadrant(v):
    return bool(v[0] >= 0 and v[1] >= 0)

u, v = np.array([1, 3]), np.array([2, 1])
print(f'u + v inside: {in_quadrant(u + v)}')
print(f'(-1) v inside: {in_quadrant(-v)}')
```

```text
u + v inside: True
(-1) v inside: False
```

## Check

```python
check(in_quadrant(u + v), 'closed under sums')
check(not in_quadrant(-v), 'not closed under scaling')
print('not a vector space')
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
