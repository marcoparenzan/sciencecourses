# 8.5 A linear map in another basis: B⁻¹AB

**Question.** The mirror on the line through $(2, 1)$ has the matrix $\begin{bmatrix}0.6&0.8\\0.8&-0.6\end{bmatrix}$. In which basis does it become simple?

**You need:** 2.3, 8.2. **You get:** how the matrix of a map changes when the basis changes.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
```

```python
A = np.array([[0.6, 0.8], [0.8, -0.6]])
B = np.array([[2, -1], [1, 2]])

plt.figure()
plt.plot([-3, 4], [-1.5, 2], '--', color=BLACK, linewidth=1, label='mirror')
arrow(B[:, 0], BLUE, label='b1, on the mirror')
arrow(B[:, 1], ORANGE, label='b2, across it')
arrow(A @ B[:, 1], '#1b9e5a', label='image of b2')
plt.axis('equal'); plt.grid(True); plt.xlim(-3, 4); plt.ylim(-3, 3); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

In the basis made of one arrow along the mirror and one across it, the movement is: keep the first, reverse the second.

## Equations

To apply the map to coordinates in $B$: translate to the standard basis, move, translate back.

$$M = B^{-1} A B \tag{1}$$

Read right to left: $B$ then $A$ then $B^{-1}$. Column $j$ of $M$ is $A b_j$ written in the basis $B$.

## Compute

```python
M = np.linalg.inv(B) @ (A @ B)
print('B^-1 A B =\n' + showm(M))
```

```text
B^-1 A B =
[ 1   0 ]
[ 0  -1 ]
```

## Check

Follow one arrow by both roads:

```python
coordinates = np.array([1.5, -2])
road1 = A @ (B @ coordinates)
road2 = B @ (M @ coordinates)
print(f'{show(road1, 4)} and {show(road2, 4)}')
check(np.linalg.norm(road1 - road2) < 1e-12, 'same arrow')
check(np.abs(M - np.diag([1, -1])).max() < 1e-12, 'diag(1, -1)')
```

```text
[1 5.5] and [1 5.5]
```

### Answer

In the basis $(2,1)$, $(-1,2)$ the mirror is $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$.

## Limits

Not every map has a basis in which it is diagonal: a shear has none (14.5).

## Exercises

1. What is the matrix of the identity in any basis?
2. In the same basis, what is the projection onto the mirror line?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Same map, new basis: $B^{-1}AB$.
- A good basis turns a full matrix into a diagonal one.
