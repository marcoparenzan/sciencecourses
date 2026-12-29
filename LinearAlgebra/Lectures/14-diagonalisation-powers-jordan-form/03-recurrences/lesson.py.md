# 14.3 Fibonacci and other recurrences

**Question.** How fast do the Fibonacci numbers grow?

**You need:** 14.2. **You get:** recurrences as matrix powers.

## The picture

Each step is the same linear movement of the pair $(F_{k+1}, F_k)$.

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
F = np.array([[1, 1], [1, 0]])
u = np.array([1, 0])
states = [u]
for k in range(7):
    u = F @ u
    states.append(u)
phi = (1 + np.sqrt(5)) / 2
plt.figure(figsize=(7, 5))
plt.plot([0, 24], [0, 24 / phi], color=ORANGE, label='eigen-direction')
plt.plot([p[0] for p in states], [p[1] for p in states], 'o-', color=BLUE, label='(F(k+1), F(k))')
plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$u_{k+1} = \begin{bmatrix}1&1\\1&0\end{bmatrix}u_k, \qquad \lambda = \frac{1 \pm \sqrt5}{2} \tag{1}$$

Hence $F_k = (\varphi^k - \psi^k)/\sqrt5$ with $\varphi \approx 1.618$ and $\psi \approx -0.618$. The $\psi$ part dies out.

## Compute

```python
psi = 1 - phi
for k in (10, 20, 30):
    print(f'F({k}) = {np.linalg.matrix_power(F, k)[0, 1]:.0f}, formula {(phi ** k - psi ** k) / np.sqrt(5):.3f}')
```

```text
F(10) = 55, formula 55.000
F(20) = 6765, formula 6765.000
F(30) = 832040, formula 832040.000
```

## Check

```python
check(np.linalg.matrix_power(F, 30)[0, 1] == 832040, 'F30')
check(abs(eig_sorted(F)[0][0].real - phi) < 1e-9, 'golden ratio')
print('growth factor phi')
```

```text
growth factor phi
```

### Answer

By a factor $\varphi = (1+\sqrt5)/2 \approx 1.618$ each step.

## Limits

Doubles hold the integers exactly only up to $2^{53}$: beyond $F_{78}$ use integers.

## Exercises

1. The matrix for $u_{k+1} = 3u_k - 2u_{k-1}$?
2. Its eigenvalues?

### Solutions

1. $\begin{bmatrix}3&-2\\1&0\end{bmatrix}$.
2. 2 and 1.

## Summary

- A linear recurrence is a matrix power; the largest eigenvalue sets the growth.
