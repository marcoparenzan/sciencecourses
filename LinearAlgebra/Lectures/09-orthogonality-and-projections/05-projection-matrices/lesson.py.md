# 9.5 Projection matrices

**Question.** $\begin{bmatrix}1&1\\0&0\end{bmatrix}$ satisfies $P^2 = P$. Is it the closest-point projection?

**You need:** 9.4. **You get:** orthogonal and oblique projections told apart.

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
oblique = np.array([[1, 1], [0, 0]])
straight = np.array([[1, 0], [0, 0]])
plt.figure(figsize=(10, 4))
for k, P, title in ((1, straight, 'orthogonal'), (2, oblique, 'oblique')):
    plt.subplot(1, 2, k)
    plt.plot([-2, 5], [0, 0], color=BLACK, linewidth=1)
    for v in ([1, 2], [3, 1], [-1, 1.5], [2, -1]):
        s = P @ v
        plt.plot([v[0], s[0]], [v[1], s[1]], color=GRAY, linewidth=1)
        plt.plot([v[0]], [v[1]], 'o', color=BLUE); plt.plot([s[0]], [s[1]], 'o', color=ORANGE)
    plt.grid(True); plt.axis('equal'); plt.xlim(-2, 5); plt.ylim(-2, 3); plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$P^2 = P \quad (\text{projection}), \qquad P^\mathsf{T} = P \quad (\text{orthogonal}) \tag{1}$$

The eigenvalues are only 0 and 1, and the rank equals the trace. $I - P$ is the projection onto what $P$ discards.

## Compute

```python
for P in (straight, oblique):
    print(showm(P) + f'\n  P^2 = P: {np.array_equal(P @ P, P)}, symmetric: {np.array_equal(P.T, P)}, rank {np.linalg.matrix_rank(P)}, trace {P[0, 0] + P[1, 1]}')
```

```text
[ 1  0 ]
[ 0  0 ]
  P^2 = P: True, symmetric: True, rank 1, trace 1
[ 1  1 ]
[ 0  0 ]
  P^2 = P: True, symmetric: False, rank 1, trace 1
```

## Check

The oblique one does not give the closest point:

```python
v = np.array([1, 2])
near = np.linalg.norm(v - straight @ v)
far = np.linalg.norm(v - oblique @ v)
print(f'distances: {num(near)} and {num(far)}')
check(near < far and np.array_equal(oblique @ oblique, oblique), 'a projection, but not the closest')
```

```text
distances: 2 and 2.8284
```

### Answer

No: it projects onto the $x$ axis along a slanted direction. It is not symmetric.

## Limits

In the rest of the course "projection" means orthogonal unless said otherwise.

## Exercises

1. Show that $(I-P)^2 = I - P$.
2. What is $\det P$ for $P \neq I$?

### Solutions

1. $I - 2P + P^2 = I - P$.
2. 0.

## Summary

- $P^2 = P$ is a projection; with $P^\mathsf{T} = P$ it is orthogonal.
