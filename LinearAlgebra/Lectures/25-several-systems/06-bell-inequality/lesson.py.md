# 25.6 Bell's inequality

**Question.** Could the outcomes of an entangled pair have been decided in advance?

**You need:** 25.3, 23.9. **You get:** the CHSH test.

## The picture

Two observers each pick one of two directions.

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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
def direction(degrees):
    return np.array([np.cos(np.radians(degrees)), np.sin(np.radians(degrees))])

plt.figure(figsize=(6, 6))
circle()
arrow(direction(0), BLUE, label='a = 0°'); arrow(direction(90), BLUE, label="a' = 90°"); arrow(direction(45), ORANGE, label='b = 45°'); arrow(direction(135), ORANGE, label="b' = 135°")
plt.axis('equal'); plt.xlim(-1.4, 1.4); plt.ylim(-0.3, 1.4); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

If each particle carried answers $\pm1$ for both directions in advance, then $a(b - b') + a'(b + b') = \pm2$, so

$$|S| = |E(a,b) - E(a,b') + E(a',b) + E(a',b')| \le 2 \tag{1}$$

Quantum mechanics with $(|00\rangle+|11\rangle)/\sqrt2$ gives $E(a,b) = \cos(a - b)$ in the $x$-$z$ plane, and $S = 2\sqrt2$.

## Compute

```python
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
s = np.sqrt(0.5)
bell = np.array([s, 0, 0, s])

def along(deg):
    return np.cos(np.radians(deg)) * Z + np.sin(np.radians(deg)) * X

def E(a, b):
    return np.vdot(bell, np.kron(along(a), along(b)) @ bell).real

S = E(0, 45) - E(0, 135) + E(90, 45) + E(90, 135)
print(f'S = {num(S)}')
best = 0
for a1 in (-1, 1):
    for a2 in (-1, 1):
        for b1 in (-1, 1):
            for b2 in (-1, 1):
                best = max(best, abs(a1 * b1 - a1 * b2 + a2 * b1 + a2 * b2))
print(f'best with answers fixed in advance: {best}')
```

```text
S = 2.8284
best with answers fixed in advance: 2
```

## Check

```python
check(abs(S - 2 * np.sqrt(2)) < 1e-9 and best == 2, '2 sqrt 2 against 2')
print('the inequality is violated')
```

```text
the inequality is violated
```

### Answer

No, not by any local assignment: experiments give $S$ well above 2.

## Limits

The violation does not send messages: each observer alone sees pure chance (25.5).

## Exercises

1. $S$ for a product state can reach?
2. $E(a, a)$ here?

### Solutions

1. At most 2.
2. 1: perfect correlation.

## Summary

- Correlations of entangled pairs exceed what stored answers allow.
