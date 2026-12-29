# 16.1 Real eigenvalues, perpendicular eigenvectors

**Question.** Why can a symmetric matrix not rotate?

**You need:** 13.1, 9.1. **You get:** the two properties of $A^\mathsf{T} = A$.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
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
t = np.linspace(0, 2 * np.pi, 200)
image = A @ np.array([np.cos(t), np.sin(t)])
plt.figure(figsize=(6, 6))
circle()
plt.plot(image[0], image[1], color=GRAY, linewidth=2)
arrow(w[0] * Q[:, 0], BLUE, label='first'); arrow(w[1] * Q[:, 1], ORANGE, label='second')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For real symmetric $A$: with $Av = \lambda v$, the number $\bar v^\mathsf{T}Av$ equals its own conjugate, so $\lambda$ is **real**. And if $\lambda_1 \ne \lambda_2$,

$$\lambda_1 v_1^\mathsf{T}v_2 = (Av_1)^\mathsf{T}v_2 = v_1^\mathsf{T}Av_2 = \lambda_2 v_1^\mathsf{T}v_2 \tag{1}$$

so $v_1^\mathsf{T}v_2 = 0$: **perpendicular**.

## Compute

```python
print(f'eigenvalues {show(w)}')
print(f'dot of the eigenvectors: {num(Q[:, 0] @ Q[:, 1], 10)}')
```

```text
eigenvalues [3.6180 1.3820]
dot of the eigenvectors: 0
```

## Check

```python
check(abs(Q[:, 0] @ Q[:, 1]) < 1e-9, 'perpendicular')
check(abs(w[0] - (5 + np.sqrt(5)) / 2) < 1e-9, 'real root')
print('a stretch along perpendicular axes')
```

```text
a stretch along perpendicular axes
```

### Answer

A rotation has complex eigenvalues; a symmetric matrix has only real ones, with perpendicular directions.

## Limits

A non-symmetric matrix may have real eigenvalues too, but then the directions are generally skew.

## Exercises

1. Is $A^\mathsf{T}A$ symmetric?
2. Sum of symmetric matrices?

### Solutions

1. Yes, always.
2. Symmetric.

## Summary

- Symmetric: real stretches along perpendicular axes.
