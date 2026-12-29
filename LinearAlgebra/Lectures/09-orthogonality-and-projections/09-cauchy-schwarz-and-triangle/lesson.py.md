# 9.9 Cauchy-Schwarz and the triangle inequality

**Question.** Can two arrows of length 3 and 4 add up to an arrow of length 8?

**You need:** 1.4, 9.3. **You get:** the two inequalities behind all estimates.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
t = np.linspace(0, 2 * np.pi, 200)
plt.figure()
plt.plot(4 * np.cos(t), 4 * np.sin(t), color=GRAY, linewidth=1, label='length 4')
plt.plot(4 + 3 * np.cos(t), 3 * np.sin(t), color=BLUE, linewidth=1, label='tip of a + b')
arrow((4, 0), BLACK, label='a')
arrow((1.5, 2.598), ORANGE, start=(4, 0), label='b, length 3')
plt.grid(True); plt.axis('equal'); plt.xlim(-5, 9); plt.ylim(-5, 5); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The tip of the sum runs on the blue circle: between 1 and 7 from the origin.

## Equations

$$\lvert u \cdot v\rvert \le \lVert u\rVert\,\lVert v\rVert \tag{1}$$

It is $\lVert\text{projection}\rVert \le \lVert u\rVert$. From it,

$$\lVert u + v\rVert \le \lVert u\rVert + \lVert v\rVert \tag{2}$$

with equality only when the arrows point the same way.

## Compute

```python
lengths = [np.linalg.norm([4 + 3 * np.cos(np.radians(deg)), 3 * np.sin(np.radians(deg))]) for deg in range(361)]
longest, shortest = max(lengths), min(lengths)
print(f'length of a + b between {num(shortest)} and {num(longest)}')
```

```text
length of a + b between 1 and 7
```

## Check

```python
rng = np.random.default_rng(10)
for k in range(1000):
    u, v = rng.standard_normal(5), rng.standard_normal(5)
    check(abs(u @ v) <= np.linalg.norm(u) * np.linalg.norm(v) + 1e-12, 'Cauchy-Schwarz')
    check(np.linalg.norm(u + v) <= np.linalg.norm(u) + np.linalg.norm(v) + 1e-12, 'triangle')
check(abs(longest - 7) < 1e-12 and abs(shortest - 1) < 1e-12, 'between 1 and 7')
```

### Answer

No: at most 7.

## Limits

The random test illustrates; the proof is (1), for every inner product.

## Exercises

1. When is (1) an equality?
2. Prove that the correlation coefficient lies in $[-1,1]$.

### Solutions

1. When one vector is a multiple of the other.
2. It is $u\cdot v/(\lVert u\rVert\lVert v\rVert)$ for the centred data: apply (1).

## Summary

- $|u\cdot v| \le |u||v|$.
- The straight path is the shortest.
