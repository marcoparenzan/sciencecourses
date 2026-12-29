# 17.1 A circle becomes an ellipse

**Question.** What are the longest and shortest radius of the image of the unit circle under $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 2.1, 16.4. **You get:** singular values, seen.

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
A = np.array([[3, 0], [4, 5]])
t = np.linspace(0, 2 * np.pi, 721)
image = A @ np.array([np.cos(t), np.sin(t)])
U, S, Vt = svd_signed(A)
plt.figure(figsize=(6, 6))
circle()
plt.plot(image[0], image[1], color=BLACK, linewidth=2)
arrow(S[0] * U[:, 0], BLUE, label='longest'); arrow(S[1] * U[:, 1], ORANGE, label='shortest')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The image of the unit circle under any matrix is an ellipse (possibly flat). Its half-axes are the **singular values** $\sigma_1 \ge \sigma_2 \ge 0$:

$$\sigma_1 = \max_{|x|=1} |Ax|, \qquad \sigma_2 = \min_{|x|=1}|Ax| \quad (2\times2) \tag{1}$$

Since $|Ax|^2 = x^\mathsf{T}(A^\mathsf{T}A)x$, the $\sigma_k^2$ are the eigenvalues of $A^\mathsf{T}A$.

## Compute

```python
lengths = np.linalg.norm(image, axis=0)
print(f'longest {num(lengths.max())}, shortest {num(lengths.min())}')
print(f'singular values {show(S)}')
```

```text
longest 6.7082, shortest 2.2361
singular values [6.7082 2.2361]
```

## Check

```python
check(abs(S[0] - 3 * np.sqrt(5)) < 1e-9 and abs(S[1] - np.sqrt(5)) < 1e-9, '3 sqrt5 and sqrt5')
check(abs(lengths.max() - S[0]) < 1e-3 and abs(lengths.min() - S[1]) < 1e-3, 'the circle agrees')
check(abs(S[0] * S[1] - abs(np.linalg.det(A))) < 1e-9, 'area factor')
print('half-axes of the ellipse')
```

```text
half-axes of the ellipse
```

### Answer

$3\sqrt5 \approx 6.708$ and $\sqrt5 \approx 2.236$.

## Limits

These are not the eigenvalues, which here are 3 and 5.

## Exercises

1. Singular values of a rotation?
2. Of a projection onto a line?

### Solutions

1. $1, 1$.
2. $1, 0$.

## Summary

- Every matrix turns circles into ellipses; the half-axes are its singular values.
