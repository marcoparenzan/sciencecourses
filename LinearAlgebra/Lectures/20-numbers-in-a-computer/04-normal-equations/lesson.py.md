# 20.4 Why the normal equations lose digits

**Question.** Why not always fit data by solving $A^\mathsf{T}Ax = A^\mathsf{T}b$?

**You need:** 10.4, 17.8. **You get:** QR against normal equations.

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
```

```python
degrees = np.arange(2, 11)

def vandermonde(n):
    return np.array([[t ** k for k in range(n)] for t in np.linspace(0, 1, 30)])

def condition(M):
    s = np.linalg.svd(M)[1]
    return s[0] / s[-1]

plt.figure(figsize=(8, 4.5))
plt.semilogy(degrees, [condition(vandermonde(n)) for n in degrees], 'o-', color=BLUE, label='condition of A')
plt.semilogy(degrees, [condition(vandermonde(n)) ** 2 for n in degrees], 'o-', color=ORANGE, label='condition of AᵀA')
plt.xlabel('number of powers'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\kappa(A^\mathsf{T}A) = \kappa(A)^2 \tag{1}$$

so about twice as many digits are lost. With $A = QR$ one solves $Rx = Q^\mathsf{T}b$, whose condition is $\kappa(A)$.

## Compute

```python
n = 9
A = vandermonde(n)
truth = np.ones(n)
b = A @ truth
normal = np.linalg.solve(A.T @ A, A.T @ b)
q = []
R = np.zeros((n, n))
for j in range(n):
    v = A[:, j].copy()
    for i in range(j):
        R[i, j] = q[i] @ v
        v = v - R[i, j] * q[i]
    R[j, j] = np.linalg.norm(v)
    q.append(v / R[j, j])
rest = b.copy()
qtb = np.zeros(n)
for i in range(n):                      # b is treated like one more column
    qtb[i] = q[i] @ rest
    rest = rest - qtb[i] * q[i]
via_qr = np.linalg.solve(R, qtb)
error_normal = np.abs(normal - truth).max()
error_qr = np.abs(via_qr - truth).max()

def short(v):
    mantissa, exponent = f'{v:.1E}'.split('E')
    return f'{mantissa}E{int(exponent)}'

print(f'error, normal equations: {short(error_normal)}')
print(f'error, QR:               {short(error_qr)}')
```

```text
error, normal equations: 5.0E-6
error, QR:               1.4E-11
```

## Check

```python
check(error_qr < error_normal / 50, 'QR keeps many more digits')
print('square the condition, lose the digits')
```

```text
square the condition, lose the digits
```

### Answer

Forming $A^\mathsf{T}A$ squares the condition number; QR or the SVD work on $A$ directly.

## Limits

For well-conditioned problems the normal equations are fine and cheaper.

## Exercises

1. $\kappa(A) = 10^8$: what is left of 16 digits with normal equations?
2. And with QR?

### Solutions

1. Essentially nothing.
2. About 8.

## Summary

- Never form $A^\mathsf{T}A$ when $A$ is nearly dependent.
