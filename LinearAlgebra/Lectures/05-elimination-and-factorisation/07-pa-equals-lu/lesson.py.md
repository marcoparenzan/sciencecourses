# 5.7 PA = LU and many right-hand sides

**Question.** We must solve the same matrix with a thousand different right-hand sides. Do we eliminate a thousand times?

**You need:** 5.4, 5.6. **You get:** factor once, solve cheaply.

## The picture

Solving with the factors is two easy walks:

| Step | System | Cost |
|---|---|---|
| once | $PA = LU$ | about $n^3/3$ |
| each $b$ | $Lc = Pb$, forwards | about $n^2/2$ |
| each $b$ | $Ux = c$, backwards | about $n^2/2$ |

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
sizes = np.arange(1, 101)
plt.figure()
plt.plot(sizes, sizes**3 / 3, color=ORANGE, linewidth=2, label='factor: n^3 / 3')
plt.plot(sizes, sizes**2, color=BLUE, linewidth=2, label='solve: n^2')
plt.grid(True); plt.xlabel('n'); plt.ylabel('multiplications'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$PA = LU \quad\Rightarrow\quad Ax = b \iff LUx = Pb \tag{1}$$

## Compute

```python
def factor(a):
    m = np.array(a, dtype=float)
    n = m.shape[0]
    order = list(range(n))
    for k in range(n):
        best = k + int(np.argmax(np.abs(m[k:, k])))
        m[[k, best]] = m[[best, k]]
        order[k], order[best] = order[best], order[k]
        for i in range(k + 1, n):
            m[i, k] /= m[k, k]
            m[i, k + 1:] = m[i, k + 1:] - m[i, k] * m[k, k + 1:]
    return order, m

def substitute(f, b):
    order, lu = f
    n = len(b)
    x = np.array([b[i] for i in order], dtype=float)
    for i in range(1, n):
        for j in range(i):
            x[i] -= lu[i, j] * x[j]
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            x[i] -= lu[i, j] * x[j]
        x[i] /= lu[i, i]
    return x

A = np.array([[0, 2, 1], [1, 1, 0], [2, 0, 1]])
f = factor(A)
print('row order: [' + ' '.join(str(i) for i in f[0]) + ']\nL and U packed:\n' + showm(f[1]))
for b in ([7, 3, 5], [3, 2, 3], [1, 0, 0]):
    print(f'b = {show(b, 0)}  x = {show(substitute(f, b), 4)}')
```

```text
row order: [2 0 1]
L and U packed:
[   2    0   1 ]
[   0    2   1 ]
[ 0.5  0.5  -1 ]
b = [7 3 5]  x = [1 2 3]
b = [3 2 3]  x = [1 1 1]
b = [1 0 0]  x = [-0.25 0.25 0.5]
```

## Check

```python
rng = np.random.default_rng(7)
for k in range(100):
    b = rng.standard_normal(3)
    check(np.linalg.norm(A @ substitute(f, b) - b) < 1e-10, 'solved')
print('100 right-hand sides solved with one factorisation')
```

```text
100 right-hand sides solved with one factorisation
```

### Answer

No. We factor once; each new right-hand side costs only two substitutions.

## Limits

If the matrix changes, the factors are lost, except for special updates such as a change of rank one.

## Exercises

1. For $n = 1000$, about how many times cheaper is a solve than the factorisation?
2. Why keep $L$ and $U$ in one array?

### Solutions

1. About 300 times.
2. The ones of $L$ need not be stored, so both fit in the space of $A$.

## Summary

- $PA = LU$ exists for every invertible matrix.
- Factor once, substitute many times.
