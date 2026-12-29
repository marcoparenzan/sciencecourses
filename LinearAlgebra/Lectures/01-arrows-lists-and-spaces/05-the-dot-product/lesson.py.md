# 1.5 The dot product: angle and shadow

**Question.** What is the angle between $(3, 4)$ and $(4, 3)$, and how long is the shadow of the second on the first?

**You need:** 1.4, the cosine. **You get:** the one product that measures angles and projections.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
a, b = np.array([3, 4]), np.array([4, 3])
shadow = np.dot(a, b) / np.dot(a, a) * a

plt.figure()
arrow(a, BLUE, 'a')
arrow(b, ORANGE, 'b')
plt.plot([b[0], shadow[0]], [b[1], shadow[1]], '--', color=GRAY, linewidth=1)
arrow(shadow, BLACK, 'shadow of b on a', width=3)
plt.grid(True); plt.axis('equal'); plt.xlim(-0.5, 6); plt.ylim(-0.5, 5); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The dashed line falls from the tip of $b$ at a right angle onto the line of $a$.

## Equations

$$a \cdot b = a_1 b_1 + a_2 b_2 \tag{1}$$
$$a \cdot b = \lVert a \rVert\,\lVert b \rVert \cos\theta \tag{2}$$

(2) follows from the law of cosines applied to the triangle with sides $a$, $b$ and $a - b$. The shadow of $b$ on the line of $a$ has length $\lVert b\rVert\cos\theta = a\cdot b / \lVert a\rVert$, and as a vector it is

$$\operatorname{proj}_a b = \frac{a \cdot b}{a \cdot a}\, a \tag{3}$$

## Compute

```python
dot = np.dot(a, b)
angle = np.degrees(np.arccos(dot / (np.linalg.norm(a) * np.linalg.norm(b))))
print(f'a.b = {dot}')
print(f'angle = {num(angle, 2)} degrees')
print(f'shadow length = {num(dot / np.linalg.norm(a), 2)}, shadow = {show(shadow, 2)}')
```

```text
a.b = 24
angle = 16.26 degrees
shadow length = 4.8, shadow = [2.88 3.84]
```

The sign tells whether two arrows agree:

```python
for deg in [0, 60, 90, 120, 180]:
    u = [np.cos(np.radians(deg)), np.sin(np.radians(deg))]
    print(f'{deg:4} degrees: dot with (1, 0) = {num(np.dot([1, 0], u), 3)}')
```

```text
   0 degrees: dot with (1, 0) = 1
  60 degrees: dot with (1, 0) = 0.5
  90 degrees: dot with (1, 0) = 0
 120 degrees: dot with (1, 0) = -0.5
 180 degrees: dot with (1, 0) = -1
```

## Check

What is left of $b$ after removing the shadow must be at right angles to $a$:

```python
rest = b - shadow
print(f'rest = {show(rest, 2)}, a.rest = {num(np.dot(a, rest), 2)}')
check(abs(np.dot(a, rest)) < 1e-12, 'right angle')
```

```text
rest = [1.12 -0.84], a.rest = 0
```

### Answer

$\cos\theta = 24/25$, so $\theta \approx 16.26°$. The shadow is 4.8 long.

## Limits

Near $0°$ and $180°$ the arc cosine loses digits. The formula needs both arrows to be non-zero.

## Exercises

1. Find a vector at right angles to $(2, 5)$.
2. What is the angle between $(1, 0)$ and $(1, 1)$?

### Solutions

1. $(-5, 2)$, or any multiple.
2. $45°$.

## Summary

- Dot product: multiply component by component and add.
- It is zero exactly at right angles, positive below $90°$, negative above.
- It gives the shadow of one arrow on another, the idea behind all projections (9.3).
