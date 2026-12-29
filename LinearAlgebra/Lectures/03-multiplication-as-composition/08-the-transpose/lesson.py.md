# 3.8 The transpose and what it reverses

**Question.** Is there a way to move a matrix from one side of a dot product to the other?

**You need:** 1.5, 3.2. **You get:** the transpose and its defining property.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def transformed_grid(A, extent=3, color=GRAY, width=0.8):
    """The square grid of side 1, after the 2 by 2 matrix A has moved it."""
    for k in range(-extent, extent + 1):
        for ends in ([[k, k], [-extent, extent]], [[-extent, extent], [k, k]]):
            moved = np.asarray(A) @ np.array(ends)
            plt.plot(moved[0], moved[1], color=color, linewidth=width)
```

```python
A = np.array([[1, 1], [0, 1]])
At = A.T

plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); transformed_grid(A, extent=2); arrow(A[:, 0], BLUE); arrow(A[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title('A: shear to the right')
plt.subplot(1, 2, 2); transformed_grid(At, extent=2); arrow(At[:, 0], BLUE); arrow(At[:, 1], ORANGE); plt.axis('equal'); plt.xlim(-4.5, 4.5); plt.ylim(-4.5, 4.5); plt.title('transpose: shear upwards')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

The transpose is **not** the inverse: it is another movement, tied to the first through lengths and angles.

## Equations

$A^\mathsf{T}$ exchanges rows and columns: $(A^\mathsf{T})_{ij} = A_{ji}$. Its property is

$$(Ax)\cdot y = x \cdot (A^\mathsf{T}y) \tag{1}$$

and it reverses products:

$$(AB)^\mathsf{T} = B^\mathsf{T}A^\mathsf{T} \tag{2}$$

A matrix with $A^\mathsf{T} = A$ is **symmetric** (16.1).

## Compute

```python
x, y = np.array([2, 3]), np.array([-1, 4])
print(f'(A x).y  = {np.dot(A @ x, y)}')
print(f'x.(At y) = {np.dot(x, At @ y)}')
B = np.array([[2, 0], [1, 3]])
print('(AB)t =\n' + showm((A @ B).T))
print('Bt At =\n' + showm(B.T @ At))
print('At A =\n' + showm(At @ A))
```

```text
(A x).y  = 7
x.(At y) = 7
(AB)t =
[ 3  1 ]
[ 3  3 ]
Bt At =
[ 3  1 ]
[ 3  3 ]
At A =
[ 1  1 ]
[ 1  2 ]
```

## Check

```python
rng = np.random.default_rng(6)
for i in range(100):
    u, v = rng.standard_normal(2), rng.standard_normal(2)
    check(abs(np.dot(A @ u, v) - np.dot(u, At @ v)) < 1e-9, 'formula (1)')
check(np.array_equal((A @ B).T, B.T @ At), 'formula (2)')
print('both hold')
```

```text
both hold
```

### Answer

Yes: it arrives on the other side as the transpose.

## Limits

With complex numbers the right partner is the conjugate transpose (18.2).

## Exercises

1. Transpose a $2\times3$ matrix: what shape?
2. Why is $A^\mathsf{T}A$ always symmetric?

### Solutions

1. $3 \times 2$.
2. $(A^\mathsf{T}A)^\mathsf{T} = A^\mathsf{T}A$ by (2).

## Summary

- Rows become columns.
- It moves a matrix across a dot product.
- It reverses the order of a product, like the inverse.
