# 21.3 The graph Laplacian

**Question.** What do the eigenvalues of $A^\mathsf{T}A$ say about a graph?

**You need:** 21.1, 16.8. **You get:** connectivity from the spectrum.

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
```

```python
n = 12

def laplacian(edges):
    L = np.zeros((n, n))
    for a, b in edges:
        L[a, a] += 1; L[b, b] += 1; L[a, b] -= 1; L[b, a] -= 1
    return L

path = [(i, i + 1) for i in range(n - 1)]
cycle = path + [(n - 1, 0)]
split = [e for e in path if e[0] != 5]
plt.figure(figsize=(8, 4.5))
for name, e, color in (('path', path, BLUE), ('cycle', cycle, ORANGE), ('two pieces', split, GREEN)):
    plt.plot(np.arange(n), np.linalg.eigvalsh(laplacian(e)), 'o-', color=color, label=name)
plt.xlabel('index'); plt.ylabel('eigenvalue'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x^\mathsf{T}Lx = \sum_{\text{edges}} (x_a - x_b)^2 \ge 0 \tag{1}$$

The multiplicity of the eigenvalue 0 is the number of **pieces**. The second smallest eigenvalue measures how well connected the graph is.

## Compute

```python
for name, e in (('path', path), ('cycle', cycle), ('two pieces', split)):
    w = np.linalg.eigvalsh(laplacian(e))
    print(f'{name:<10} zeros {np.sum(np.abs(w) < 1e-9)}, second smallest {num(w[1])}')
```

```text
path       zeros 1, second smallest 0.0681
cycle      zeros 1, second smallest 0.2679
two pieces zeros 2, second smallest 0
```

## Check

```python
check(np.sum(np.abs(np.linalg.eigvalsh(laplacian(split))) < 1e-9) == 2, 'two pieces')
check(np.linalg.eigvalsh(laplacian(cycle))[1] > np.linalg.eigvalsh(laplacian(path))[1], 'the cycle is better connected')
print('zero counts the pieces')
```

```text
zero counts the pieces
```

### Answer

How many pieces it has, and how tightly each hangs together.

## Limits

Different graphs can have the same spectrum.

## Exercises

1. $L$ times the constant vector?
2. $\operatorname{tr}L$?

### Solutions

1. 0.
2. Twice the number of edges.

## Summary

- The Laplacian is the second difference on a graph.
