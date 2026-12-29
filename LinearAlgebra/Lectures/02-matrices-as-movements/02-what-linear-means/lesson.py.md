# 2.2 What "linear" means: grids stay grids, the origin stays put

**Question.** Three rules move the plane: $f(x,y) = (2x - y,\; x + y)$, $g(x,y) = (x + 2,\; y)$ and $h(x,y) = (x,\; y + x^2/4)$. Which of them is a matrix?

**You need:** 2.1. **You get:** the test that tells which movements a matrix can describe.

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
def draw(move, title):
    t = np.linspace(-3, 3, 61)
    for k in range(-3, 4):
        for x, y in (move(k + 0 * t, t), move(t, k + 0 * t)):
            plt.plot(x, y, color=GRAY, linewidth=0.8)
    ox, oy = move(0, 0)
    plt.plot([ox], [oy], 'o', color=BLACK, markersize=8)
    plt.axis('equal'); plt.xlim(-6, 6); plt.ylim(-6, 6); plt.title(title)

plt.figure(figsize=(12, 4))
plt.subplot(1, 3, 1); draw(lambda x, y: (2 * x - y, x + y), 'f')
plt.subplot(1, 3, 2); draw(lambda x, y: (x + 2, y), 'g')
plt.subplot(1, 3, 3); draw(lambda x, y: (x, y + x * x / 4), 'h')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The black dot is where the origin lands. Under $f$ the lines stay straight and evenly spaced and the origin stays. Under $g$ the origin moves. Under $h$ lines bend.

## Equations

A movement $T$ is **linear** when it keeps the two operations of 1.2:

$$T(u + v) = T(u) + T(v) \tag{1}$$
$$T(t\,v) = t\,T(v) \tag{2}$$

Taking $t = 0$ in (2) gives $T(0) = 0$: **the origin cannot move**. Every linear movement of the plane is a matrix, because (1) and (2) give $T(x e_1 + y e_2) = x\,T(e_1) + y\,T(e_2)$.

## Compute

Test (1) and (2) on two arrows:

```python
def f(v):
    return np.array([2 * v[0] - v[1], v[0] + v[1]])

def g(v):
    return np.array([v[0] + 2, v[1]])

def h(v):
    return np.array([v[0], v[1] + v[0] * v[0] / 4])

def is_linear(T):
    u, v = np.array([1, 2]), np.array([-3, 1])
    return bool(np.linalg.norm(T(u + v) - (T(u) + T(v))) < 1e-12 and np.linalg.norm(T(3 * u) - 3 * T(u)) < 1e-12)

print(f'f: {is_linear(f)}, g: {is_linear(g)}, h: {is_linear(h)}')
```

```text
f: True, g: False, h: False
```

## Check

For $f$, the matrix made of the images of the basis arrows gives the same results everywhere:

```python
A = np.column_stack([f([1, 0]), f([0, 1])])
print(showm(A))
rng = np.random.default_rng(3)
for i in range(100):
    v = rng.standard_normal(2)
    check(np.linalg.norm(f(v) - A @ v) < 1e-12, 'f is A')
check(is_linear(f) and not is_linear(g) and not is_linear(h), 'only f')
```

```text
[ 2  -1 ]
[ 1   1 ]
```

### Answer

Only $f$, with matrix $\begin{bmatrix}2&-1\\1&1\end{bmatrix}$.

## Limits

A test on two arrows can show that a rule is **not** linear; it cannot prove that it is. The proof is the algebra of (1) and (2) for all vectors. The word "linear" is stricter than in school: the line $y = x + 2$ is not a linear function here.

## Exercises

1. Is $T(x,y) = (y, x)$ linear?
2. Is $T(x,y) = (xy, 0)$?

### Solutions

1. Yes: it is the matrix $\begin{bmatrix}0&1\\1&0\end{bmatrix}$.
2. No: $T(2,2) = (4, 0)$, not $2\,T(1,1) = (2, 0)$.

## Summary

- Linear: sums and multiples are preserved.
- The origin stays, grid lines stay straight, parallel and evenly spaced.
- Exactly the linear movements are matrices.
