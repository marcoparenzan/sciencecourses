# 16.8 The Rayleigh quotient

**Question.** What is the largest value of $x^\mathsf{T}Ax$ on the unit circle?

**You need:** 16.2. **You get:** eigenvalues as maxima.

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
A = np.array([[3, 1], [1, 2]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
th = np.linspace(0, 360, 361)

def R(x):
    return (x @ A @ x) / (x @ x)

values = np.array([R(np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])) for d in th])
plt.figure(figsize=(8, 4.5))
plt.plot(th, values, color=BLUE, linewidth=2)
plt.plot([0, 360], [w[0], w[0]], '--', color=ORANGE, label='largest eigenvalue')
plt.plot([0, 360], [w[1], w[1]], '--', color='#1b9e5a', label='smallest eigenvalue')
plt.xlabel('direction, degrees'); plt.legend(loc='upper right'); plt.ylim(1, 4.5)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$R(x) = \frac{x^\mathsf{T}Ax}{x^\mathsf{T}x}, \qquad \lambda_{\min} \le R(x) \le \lambda_{\max} \tag{1}$$

because in eigen-coordinates $R$ is a weighted average of the eigenvalues. The extremes are reached at the eigenvectors, where the slope is zero.

## Compute

```python
print(f'max {num(values.max())}, min {num(values.min())}')
print(f'eigenvalues {show(w, 4)}')
```

```text
max 3.618, min 1.382
eigenvalues [3.618 1.382]
```

## Check

```python
check(abs(values.max() - w[0]) < 1e-3 and abs(values.min() - w[1]) < 1e-3, 'extremes')
check(abs(R(Q[:, 0]) - w[0]) < 1e-9, 'reached at the eigenvector')
print('largest value = largest eigenvalue')
```

```text
largest value = largest eigenvalue
```

### Answer

The largest eigenvalue, $(5+\sqrt5)/2 \approx 3.618$.

## Limits

For non-symmetric matrices the quotient sees only the symmetric part.

## Exercises

1. An error of order $\epsilon$ in $x$ near an eigenvector: what error in $R$?
2. Maximum of $R$ for $\mathrm{diag}(1,5,2)$?

### Solutions

1. Of order $\epsilon^2$.
2. 5.

## Summary

- Eigenvalues solve optimisation problems.
