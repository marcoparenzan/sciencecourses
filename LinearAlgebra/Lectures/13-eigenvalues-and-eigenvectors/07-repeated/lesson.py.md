# 13.7 Repeated eigenvalues

**Question.** $2I$ and $\begin{bmatrix}2&1\\0&2\end{bmatrix}$ have the same eigenvalues. Do they have the same eigenvectors?

**You need:** 13.2, 6.6. **You get:** algebraic and geometric multiplicity.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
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
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
A, B = np.array([[2, 0], [0, 2]]), np.array([[2, 1], [0, 2]])
plt.figure(figsize=(10, 5))
for k, M in ((1, A), (2, B)):
    plt.subplot(1, 2, k)
    for t in np.linspace(0, 2 * np.pi, 17)[:16]:
        v = np.array([np.cos(t), np.sin(t)])
        w = M @ v
        plt.plot([v[0], w[0]], [v[1], w[1]], color=BLUE, linewidth=1)
    circle(); plt.axis('equal'); plt.xlim(-3, 3); plt.ylim(-3, 3); plt.title('all directions kept' if k == 1 else 'one direction kept')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **algebraic** multiplicity of $\lambda$ is how often it is a root; the **geometric** multiplicity is $\dim N(A - \lambda I)$:

$$1 \le \text{geometric} \le \text{algebraic} \tag{1}$$

When they differ, there are not enough eigenvectors: the matrix is **defective**.

## Compute

```python
for M in (A, B):
    N = special_solutions(M - 2 * np.eye(2))
    print(f'geometric multiplicity {N.shape[1]}')
```

```text
geometric multiplicity 2
geometric multiplicity 1
```

## Check

```python
check(np.array_equal(np.poly(A), np.poly(B)), 'same polynomial')
check(special_solutions(A - 2 * np.eye(2)).shape[1] == 2 and special_solutions(B - 2 * np.eye(2)).shape[1] == 1, '2 and 1')
print('same eigenvalues, different eigenvectors')
```

```text
same eigenvalues, different eigenvectors
```

### Answer

No. $2I$ keeps every direction; the other keeps only the $x$ axis.

## Limits

In floating point a repeated root splits into two close ones: deciding "repeated" needs a tolerance.

## Exercises

1. Is every matrix with distinct eigenvalues non-defective?
2. Geometric multiplicity of 0 for the zero matrix of size 3?

### Solutions

1. Yes.
2. 3.

## Summary

- Repeated roots may or may not bring enough eigenvectors.
