# 14.6 Jordan form

**Question.** What is the simplest matrix of $\begin{bmatrix}5&-1\\4&1\end{bmatrix}$ in a suitable basis?

**You need:** 14.5. **You get:** chains and Jordan blocks.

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
A = np.array([[5, -1], [4, 1]])
v, g = np.array([1, 2]), np.array([1, 1])
plt.figure(figsize=(6, 6))
arrow(v, BLUE, label='v, eigenvector'); arrow(g, ORANGE, label='g')
arrow(A @ g, '#1b9e5a', label='A g = 3 g + v')
plt.axis('equal'); plt.xlim(0, 5); plt.ylim(0, 5); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The only eigenvalue is 3, with one eigenvector $v$. Find a second vector $g$ with

$$(A - 3I)g = v \tag{1}$$

Then $Av = 3v$, $Ag = 3g + v$: in the basis $v, g$

$$S^{-1}AS = \begin{bmatrix}3&1\\0&3\end{bmatrix} \tag{2}$$

**Every** square matrix is similar to a diagonal of such blocks, over the complex numbers.

## Compute

```python
S = np.column_stack([v, g])
Jf = np.linalg.inv(S) @ A @ S
print('S^-1 A S =\n' + showm(Jf))
```

```text
S^-1 A S =
[ 3  1 ]
[ 0  3 ]
```

## Check

```python
check(np.abs(Jf - [[3, 1], [0, 3]]).max() < 1e-12, 'Jordan block')
print('one block of size 2')
```

```text
one block of size 2
```

### Answer

$\begin{bmatrix}3&1\\0&3\end{bmatrix}$: one Jordan block, with $v = (1,2)$ and $g = (1,1)$.

## Limits

The Jordan form is for thinking, not computing: a tiny perturbation changes its blocks.

## Exercises

1. Blocks of a diagonalisable matrix?
2. Is (1) solved by one $g$ only?

### Solutions

1. All of size 1.
2. No: add any multiple of $v$.

## Summary

- Missing eigenvectors are replaced by chains: ones above the diagonal.
