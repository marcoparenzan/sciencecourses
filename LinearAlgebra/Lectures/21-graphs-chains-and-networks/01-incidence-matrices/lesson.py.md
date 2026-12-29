# 21.1 Incidence matrices

**Question.** Which matrix describes a network of 4 points and 5 wires?

**You need:** 7.6. **You get:** graphs as matrices.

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
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
```

```python
at = [(0, 0), (1, 1), (2, 0), (1, -1)]
edges = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 2)]
plt.figure(figsize=(7, 5))
for e, (a, b) in enumerate(edges):
    plt.plot([at[a][0], at[b][0]], [at[a][1], at[b][1]], color=GRAY, linewidth=2)
    plt.text((at[a][0] + at[b][0]) / 2, (at[a][1] + at[b][1]) / 2 + 0.08, f'e{e + 1}')
for i, p in enumerate(at):
    plt.plot([p[0]], [p[1]], 'o', color=BLUE, markersize=12); plt.text(p[0] + 0.07, p[1] + 0.07, f'{i + 1}')
plt.axis('equal'); plt.xlim(-0.4, 2.4); plt.ylim(-1.4, 1.4)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

One row for each edge, $-1$ at its start and $+1$ at its end. Then $(Ax)_e$ is the **difference** of $x$ along edge $e$.

$$N(A) = \text{constants}, \qquad \operatorname{rank}A = n - 1, \qquad \dim N(A^\mathsf{T}) = m - n + 1 \tag{1}$$

for a connected graph: the last are the independent **loops**.

## Compute

```python
A = np.zeros((5, 4))
for e, (a, b) in enumerate(edges):
    A[e, a], A[e, b] = -1, 1
rank = np.linalg.matrix_rank(A)
print('A =\n' + showm(A))
print(f'rank {rank}, loops {5 - rank}')
print('loops:\n' + showm(special_solutions(A.T)))
```

```text
A =
[ -1   1  0   0 ]
[  0  -1  1   0 ]
[ -1   0  1   0 ]
[ -1   0  0   1 ]
[  0   0  1  -1 ]
rank 3, loops 2
loops:
[ -1  -1 ]
[ -1  -1 ]
[  1   0 ]
[  0   1 ]
[  0   1 ]
```

## Check

```python
check(rank == 3 and special_solutions(A.T).shape[1] == 2, '3 and 2')
check(np.all(A @ np.ones(4) == 0), 'constants have no differences')
print('two independent loops')
```

```text
two independent loops
```

### Answer

The $5\times4$ incidence matrix, of rank 3.

## Limits

The orientation of an edge is a convention: flipping it changes a sign, not the subspaces.

## Exercises

1. Loops in a tree?
2. Rank for two separate pieces with $n$ points in all?

### Solutions

1. None.
2. $n - 2$.

## Summary

- Differences, loops and connectedness are the four subspaces.
