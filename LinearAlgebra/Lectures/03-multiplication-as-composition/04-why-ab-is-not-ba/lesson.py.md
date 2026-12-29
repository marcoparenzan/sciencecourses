# 3.4 Why AB is not BA

**Question.** Turn by $90°$ and then mirror on the $x$ axis, or mirror first and then turn: is it the same?

**You need:** 2.3, 2.4, 3.1. **You get:** that order is part of a product, and how to see it.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
R = np.array([[0, -1], [1, 0]])
F = np.array([[1, 0], [0, -1]])
fx = np.array([0, 1, 1, 0.4, 0.4, 0])
fy = np.array([0, 0, 0.4, 0.4, 2, 2])

def shape(M, color):
    x, y = M @ np.array([fx, fy])
    plt.fill(x, y, color=color, alpha=0.6)

plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1); shape(np.eye(2), GRAY); plt.axis('equal'); plt.xlim(-2.5, 2.5); plt.ylim(-2.5, 2.5); plt.grid(True); plt.title('start')
plt.subplot(1, 3, 2); shape(F @ R, BLUE); plt.axis('equal'); plt.xlim(-2.5, 2.5); plt.ylim(-2.5, 2.5); plt.grid(True); plt.title('turn, then mirror (FR)')
plt.subplot(1, 3, 3); shape(R @ F, ORANGE); plt.axis('equal'); plt.xlim(-2.5, 2.5); plt.ylim(-2.5, 2.5); plt.grid(True); plt.title('mirror, then turn (RF)')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$AB \neq BA \quad \text{in general} \tag{1}$$

The **commutator** $[A, B] = AB - BA$ measures the difference; it is zero exactly when the two commute. It returns in quantum mechanics as the source of uncertainty (23.8).

## Compute

```python
FR = F @ R
RF = R @ F
print('F R =\n' + showm(FR))
print('R F =\n' + showm(RF))
```

```text
F R =
[  0  -1 ]
[ -1   0 ]
R F =
[ 0  1 ]
[ 1  0 ]
```

Some pairs do commute:

```python
def rotation(d):
    t = np.radians(d)
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])

ab = rotation(20) @ rotation(50)
ba = rotation(50) @ rotation(20)
print(showm(ab))
print(showm(ba))
```

```text
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
[  0.342  -0.9397 ]
[ 0.9397    0.342 ]
```

## Check

```python
check(not np.array_equal(FR, RF), 'F R differs from R F')
check(np.max(np.abs(ab - ba)) < 1e-12, 'plane rotations commute')
print(f'det FR = {num(np.linalg.det(FR))}, det RF = {num(np.linalg.det(RF))}')
```

```text
det FR = -1, det RF = -1
```

### Answer

No. One gives the mirror on the line $y = -x$, the other the mirror on $y = x$.

## Limits

Equal determinants do not mean equal matrices: here both are $-1$.

## Exercises

1. Do two stretches along the axes commute?
2. Does every matrix commute with $2I$?

### Solutions

1. Yes: diagonal matrices commute.
2. Yes: scaling before or after is the same.

## Summary

- The order of a product is the order of the movements.
- Plane rotations commute, as do diagonal matrices; most pairs do not.
