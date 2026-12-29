# 21.2 Kirchhoff's laws are the four subspaces

**Question.** How do the currents divide in a network with a battery?

**You need:** 21.1, 16.5. **You get:** $A^\mathsf{T}CA$.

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
```

```python
edges = [(0, 1), (1, 2), (0, 2), (0, 3), (3, 2)]
A = np.zeros((5, 4))
for e, (a, b) in enumerate(edges):
    A[e, a], A[e, b] = -1, 1
C = np.eye(5)                                  # unit conductances
K = A.T @ C @ A
inject = np.array([1, 0, -1, 0])               # 1 A in at node 1, out at node 3
free = [0, 1, 3]
v = np.linalg.solve(K[np.ix_(free, free)], np.array([1, 0, 0]))
potential = np.array([v[0], v[1], 0, v[2]])
current = -(A @ potential)
plt.figure(figsize=(7, 4))
plt.bar([1, 2, 3, 4, 5], current, color=BLUE)
plt.xlabel('edge'); plt.title('current in each wire')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Potentials $x$, voltages $-Ax$, currents $y = -CAx$, and conservation $A^\mathsf{T}y = -f$:

$$A^\mathsf{T}CA\,x = f \tag{1}$$

Voltage law: voltages lie in $C(A)$. Current law: currents without sources lie in $N(A^\mathsf{T})$. One node must be grounded, because constants are in the null space.

## Compute

```python
print(f'potentials {show(potential, 3)}')
print(f'currents   {show(current, 3)}')
```

```text
potentials [0.5 0.25 0 0.25]
currents   [0.25 0.25 0.5 0.25 0.25]
```

## Check

```python
check(np.abs(A.T @ current + inject).max() < 1e-9, 'current law')
check(abs(current[2] - 0.5) < 1e-9 and abs(current[0] - 0.25) < 1e-9, 'half direct, a quarter each side')
print('conserved at every node')
```

```text
conserved at every node
```

### Answer

Half through the direct wire, a quarter through each two-wire path.

## Limits

Linear resistors only.

## Exercises

1. Is $A^\mathsf{T}CA$ invertible before grounding?
2. Total resistance between nodes 1 and 3?

### Solutions

1. No: constants.
2. $0.5\ \Omega$.

## Summary

- Networks are $A^\mathsf{T}CA$: symmetric and, once grounded, positive definite.
