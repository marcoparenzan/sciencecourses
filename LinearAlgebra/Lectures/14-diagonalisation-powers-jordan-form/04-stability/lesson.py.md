# 14.4 Stability of repeated steps

**Question.** When does $x_{k+1} = Ax_k$ die out?

**You need:** 14.2, 13.6. **You get:** the spectral radius.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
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
cases = [('radius 0.9', 0.9), ('radius 1', 1.0), ('radius 1.1', 1.1)]

def step(r):
    return r * np.array([[np.cos(0.4), -np.sin(0.4)], [np.sin(0.4), np.cos(0.4)]])

plt.figure(figsize=(6, 6))
for (name, r), color in zip(cases, (BLUE, GRAY, ORANGE)):
    x = np.array([1.0, 0])
    path = [x]
    for i in range(30):
        x = step(r) @ x
        path.append(x)
    plt.plot([p[0] for p in path], [p[1] for p in path], color=color, label=name)
plt.axis('equal'); plt.grid(True); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The **spectral radius** is $\rho(A) = \max_k |\lambda_k|$. Then

$$A^k \to 0 \iff \rho(A) < 1 \tag{1}$$

With $\rho > 1$ some starts grow without bound. With $\rho = 1$ the eigenvectors decide.

## Compute

```python
B = np.array([[0.5, 10], [0, 0.5]])
norms = [np.abs(np.linalg.matrix_power(B, k)).max() for k in (1, 5, 10, 40)]
print('rho = 0.5, largest entry of B^k at k = 1,5,10,40: [' + ' '.join(f'{float(v):.3G}' for v in norms) + ']')
```

```text
rho = 0.5, largest entry of B^k at k = 1,5,10,40: [10 3.12 0.195 7.28E-10]
```

## Check

```python
for name, r in cases:
    check(abs(abs(eig_sorted(step(r))[0][0]) - r) < 1e-9, name)
check(norms[0] > 5 and norms[3] < 1e-8, 'grows before it dies')
print('decay if and only if rho < 1')
```

```text
decay if and only if rho < 1
```

### Answer

When every eigenvalue has modulus below 1.

## Limits

The limit says nothing about the way there: $B$ above first grows, and much.

## Exercises

1. $\rho$ of a rotation?
2. Does $\begin{bmatrix}1&1\\0&1\end{bmatrix}^k$ stay bounded?

### Solutions

1. 1.
2. No: the corner entry is $k$.

## Summary

- $\rho < 1$: everything dies out, though perhaps not at once.
