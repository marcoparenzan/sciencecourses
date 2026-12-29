# 6.2 Subspaces

**Question.** Which of these sets of the plane is a subspace: $x + y = 0$, $x + y = 1$, $xy = 0$?

**You need:** 6.1. **You get:** the test for a space inside a space.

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
t = np.linspace(-3, 3)
plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1); plt.plot(t, -t, color=BLUE, linewidth=2); arrow((1, -1), BLACK); plt.grid(True); plt.axis('equal'); plt.title('x + y = 0')
plt.subplot(1, 3, 2); plt.plot(t, 1 - t, color=ORANGE, linewidth=2); arrow((1, 0), BLACK); arrow((2, 0), GRAY, width=1); plt.grid(True); plt.axis('equal'); plt.title('x + y = 1')
plt.subplot(1, 3, 3); plt.plot(t, 0 * t, color='#1b9e5a', linewidth=2); plt.plot(0 * t, t, color='#1b9e5a', linewidth=2); arrow((2, 0), BLACK); arrow((0, 2), BLACK); arrow((2, 2), ORANGE); plt.grid(True); plt.axis('equal'); plt.title('x y = 0')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

In the middle, twice an element leaves the line. On the right, the sum of two elements leaves the cross.

## Equations

A non-empty subset $S$ is a **subspace** when

$$u, v \in S \Rightarrow u + v \in S, \qquad v \in S \Rightarrow a v \in S \tag{1}$$

So it contains $0$. The subspaces of the plane are $\{0\}$, the lines through the origin and the plane; of space, also the planes through the origin.

## Compute

```python
def closed(inside, u, v):
    u, v = np.array(u), np.array(v)
    return bool(inside(u + v) and inside(2 * u) and inside(0 * u))

a = closed(lambda p: p[0] + p[1] == 0, [1, -1], [3, -3])
b = closed(lambda p: p[0] + p[1] == 1, [1, 0], [0, 1])
c = closed(lambda p: p[0] * p[1] == 0, [2, 0], [0, 2])
print(f'x+y=0: {a}, x+y=1: {b}, xy=0: {c}')
```

```text
x+y=0: True, x+y=1: False, xy=0: False
```

## Check

```python
check(a and not b and not c, 'only the first')
print('as the figure says')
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
