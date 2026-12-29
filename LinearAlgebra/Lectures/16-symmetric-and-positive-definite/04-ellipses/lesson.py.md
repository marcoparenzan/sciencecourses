# 16.4 Ellipses and principal axes

**Question.** What are the axes of the ellipse $5x^2 + 6xy + 5y^2 = 8$?

**You need:** 16.3. **You get:** eigenvalues as sizes of an ellipse.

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
A = np.array([[5, 3], [3, 5]])
w, Q = eig_sorted(A)
w, Q = w.real, Q.real
axis = np.sqrt(8 / w)
t = np.linspace(0, 2 * np.pi, 200)
points = Q @ np.array([axis[0] * np.cos(t), axis[1] * np.sin(t)])
plt.figure(figsize=(6, 6))
plt.plot(points[0], points[1], color=BLACK, linewidth=2)
arrow(axis[0] * Q[:, 0], BLUE, label='short axis'); arrow(axis[1] * Q[:, 1], ORANGE, label='long axis')
plt.axis('equal'); plt.xlim(-2, 2); plt.ylim(-2, 2); plt.grid(True); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $A$ positive definite, $x^\mathsf{T}Ax = c$ reads $\lambda_1y_1^2 + \lambda_2y_2^2 = c$: an ellipse with half-axes

$$a_k = \sqrt{c/\lambda_k} \quad\text{along } q_k \tag{1}$$

Large eigenvalue, short axis.

## Compute

```python
print(f'eigenvalues {show(w, 2)}, half-axes {show(axis, 2)}')
```

```text
eigenvalues [8 2], half-axes [1 2]
```

## Check

```python
for p in points.T:
    check(abs(p @ A @ p - 8) < 1e-9, 'on the ellipse')
check(abs(axis[0] - 1) < 1e-9 and abs(axis[1] - 2) < 1e-9, '1 and 2')
print('half-axes 1 and 2')
```

```text
half-axes 1 and 2
```

### Answer

Half-length 1 along $(1,1)$ and 2 along $(1,-1)$.

## Limits

With eigenvalues of mixed sign the curve is a hyperbola.

## Exercises

1. Half-axes of $x^2/9 + y^2 = 1$?
2. Area of an ellipse from $\det A$?

### Solutions

1. 3 and 1.
2. $\pi c/\sqrt{\det A}$.

## Summary

- Eigenvectors are the axes; eigenvalues fix their lengths.
