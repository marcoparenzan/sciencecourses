# 3.5 Associativity, powers, and the identity

**Question.** A wheel turns by $45°$ at each step. Where are the spokes after 10 steps?

**You need:** 3.1. **You get:** brackets that do not matter, powers of a matrix, and the matrix that does nothing.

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
```

```python
a = np.pi / 4
R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])

def power(M, n):
    result = np.eye(M.shape[0])
    for i in range(n):
        result = M @ result
    return result

plt.figure()
for n in range(8):
    v = power(R, n) @ [1, 0]
    arrow(v, BLUE if n == 0 else ORANGE if n == 2 else GRAY)
    plt.plot([1.15 * v[0]], [1.15 * v[1]], 'o', color=BLACK, markersize=3)
plt.axis('equal'); plt.xlim(-1.5, 1.5); plt.ylim(-1.5, 1.5); plt.title('the powers of R applied to (1, 0)')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Blue: the start, $R^0$. Orange: $R^2$, a quarter turn. $R^8$ brings the start back.

## Equations

Composition does not care about brackets:

$$(AB)C = A(BC) \tag{1}$$

because both mean: first $C$, then $B$, then $A$. So $A^n = A A \cdots A$ is well defined, and $A^m A^n = A^{m+n}$. The **identity** $I$ moves nothing:

$$AI = IA = A, \qquad A^0 = I \tag{2}$$

## Compute

```python
print('R^8 =\n' + showm(power(R, 8)))
print('R^10 =\n' + showm(power(R, 10)))
```

```text
R^8 =
[ 1  0 ]
[ 0  1 ]
R^10 =
[ 0  -1 ]
[ 1   0 ]
```

The brackets change the cost, not the result. For $ABv$, computing $A(Bv)$ is much cheaper than $(AB)v$:

```python
size = 1000
print(f'(A B) v: {size ** 3 + size ** 2} multiplications')
print(f'A (B v): {2 * size ** 2} multiplications')
```

```text
(A B) v: 1001000000 multiplications
A (B v): 2000000 multiplications
```

## Check

```python
R2 = power(R, 2)
check(np.max(np.abs(power(R, 10) - R2)) < 1e-12, 'R^10 = R^2')
print(showm(R2))
```

```text
[ 0  -1 ]
[ 1   0 ]
```

### Answer

As after 2 steps: $R^{10} = R^8 R^2 = R^2$, a quarter turn.

## Limits

Associative is not commutative: brackets may move, factors may not. Large powers are better computed with eigenvalues (14.2).

## Exercises

1. What is $S^{100}$ for the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?
2. What is $P^{100}$ for a projection?

### Solutions

1. $\begin{bmatrix}1&100\\0&1\end{bmatrix}$.
2. $P$.

## Summary

- Brackets are free, order is not.
- $A^n$ is the movement done $n$ times.
- $I$ is the movement that does nothing.
