# 21.4 Cutting a graph with an eigenvector

**Question.** How can two communities be found in a network?

**You need:** 21.3. **You get:** the Fiedler vector.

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
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
at = [(0, 1), (0, -1), (1, 0), (0.3, 0.2), (3, 0), (4, 1), (4, -1), (3.7, 0.2)]
edges = [(0, 1), (0, 3), (1, 3), (0, 2), (1, 2), (2, 3), (4, 5), (4, 6), (5, 7), (6, 7), (4, 7), (5, 6), (2, 4)]
L = np.zeros((8, 8))
for a, b in edges:
    L[a, a] += 1; L[b, b] += 1; L[a, b] -= 1; L[b, a] -= 1
w, V = eig_sorted(L)
fiedler = V[:, 6].real
plt.figure(figsize=(8, 4))
for a, b in edges:
    plt.plot([at[a][0], at[b][0]], [at[a][1], at[b][1]], color=GRAY, linewidth=1.5)
for i in range(8):
    plt.plot([at[i][0]], [at[i][1]], 'o', color=BLUE if fiedler[i] > 0 else ORANGE, markersize=14)
plt.axis('equal'); plt.xlim(-0.5, 4.5); plt.ylim(-1.5, 1.5)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The eigenvector of the second smallest eigenvalue minimises $x^\mathsf{T}Lx$ among $x$ with $\sum x = 0$, $|x| = 1$: neighbours get similar values. Its **signs** split the graph where few edges cross.

## Compute

```python
print(f'Fiedler vector {show(fiedler, 2)}')
crossing = sum(1 for a, b in edges if (fiedler[a] > 0) != (fiedler[b] > 0))
print(f'edges cut: {crossing}')
```

```text
Fiedler vector [0.38 0.38 0.25 0.38 -0.25 -0.38 -0.38 -0.38]
edges cut: 1
```

## Check

```python
check(crossing == 1, 'one bridge')
check(len(set(fiedler[:4] > 0)) == 1, 'the first four together')
print('two communities')
```

```text
two communities
```

### Answer

By the signs of the second eigenvector of the Laplacian.

## Limits

The cut tends to be balanced but is a heuristic: the best cut is a hard combinatorial problem.

## Exercises

1. More than two groups?
2. Sign of the whole eigenvector?

### Solutions

1. Use several eigenvectors.
2. Arbitrary: only the split matters.

## Summary

- Smooth eigenvectors draw the natural borders.
