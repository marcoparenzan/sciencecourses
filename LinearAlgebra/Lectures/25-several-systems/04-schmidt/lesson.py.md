# 25.4 The Schmidt decomposition is an SVD

**Question.** How entangled is $\cos\theta|00\rangle + \sin\theta|11\rangle$, and any other two-qubit state?

**You need:** 25.3, 17.3. **You get:** a number for entanglement.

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
def svd_signed(A):
    """Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive."""
    U, S, Vt = np.linalg.svd(np.array(A, dtype=float), full_matrices=False)
    for j in range(len(S)):
        size = np.abs(U[:, j])
        if U[int(np.argmax(size >= size.max() - 1e-9)), j] < 0:
            U[:, j], Vt[j] = -U[:, j], -Vt[j]
    return U, S, Vt
```

```python
th = np.linspace(0, 90, 91)

def entropy(p):
    p = np.asarray(p)
    p = p[p > 1e-15]
    return -np.sum(p * np.log2(p))

plt.figure(figsize=(8, 4.5))
plt.plot(th, [entropy([np.cos(np.radians(d)) ** 2, np.sin(np.radians(d)) ** 2]) for d in th], color=BLUE, linewidth=2)
plt.xlabel('θ, degrees'); plt.ylabel('entanglement, bits')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The SVD of the amplitude table $C = U\Sigma V^\dagger$ gives

$$|\psi\rangle = \sum_k \sigma_k |u_k\rangle|v_k\rangle, \qquad \sum\sigma_k^2 = 1 \tag{1}$$

The entropy $S = -\sum \sigma_k^2\log_2\sigma_k^2$ is 0 for products and 1 bit for a Bell state.

## Compute

```python
C = np.array([[0.5, 0.5], [0.5, -0.1]])
C = C / np.sqrt(np.sum(C * C))
sigma = np.linalg.svd(C)[1]
print(f'Schmidt coefficients {show(sigma, 4)}')
print(f'entanglement {num(entropy(sigma * sigma))} bits')
```

```text
Schmidt coefficients [0.8983 0.4394]
entanglement 0.7079 bits
```

## Check

```python
check(abs(np.sum(sigma * sigma) - 1) < 1e-12, 'normalised')
U, S, Vt = svd_signed(C)
rebuilt = np.zeros((2, 2))
for k in range(2):
    rebuilt = rebuilt + S[k] * np.outer(U[:, k], Vt[k])
check(np.abs(rebuilt - C).max() < 1e-12, 'decomposition')
print('singular values measure entanglement')
```

```text
singular values measure entanglement
```

### Answer

The singular values of the table tell: here $H(\cos^2\theta)$ bits, at most 1.

## Limits

The library `Svd` is for real tables; for complex ones take the eigenvalues of $CC^\dagger$.

## Exercises

1. Schmidt coefficients of a Bell state?
2. Largest number of terms for a qubit and a qutrit?

### Solutions

1. $1/\sqrt2$ twice.
2. Two.

## Summary

- Any two-part state is a short sum of paired orthogonal states.
