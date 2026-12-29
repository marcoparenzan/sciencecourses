# 7.4 All solutions: one particular plus the null space

**Question.** Write **all** solutions of $Ax = (1,5,6)$ for the matrix of 7.3.

**You need:** 7.2, 7.3. **You get:** the complete solution.

## The picture

In two unknowns, $x + 2y = 4$:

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
def special_solutions(A):
    """A basis of the null space: one column for each free variable, which is 1 while the other free ones are 0."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    free = [c for c in range(cols) if c not in pivots]
    basis = np.zeros((cols, len(free)))
    for k, f in enumerate(free):
        basis[f, k] = 1
        for i, p in enumerate(pivots):
            basis[p, k] = -R[i, f]
    return basis
def rref(A):
    """The reduced row echelon form of A and the numbers of its pivot columns."""
    R = np.array(A, dtype=float)
    rows, cols = R.shape
    pivots, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        best = r + int(np.argmax(np.abs(R[r:, c])))
        if abs(R[best, c]) < 1e-12:
            continue
        R[[r, best]] = R[[best, r]]
        R[r] = R[r] / R[r, c]
        for i in range(rows):
            if i != r:
                R[i] = R[i] - R[i, c] * R[r]
        pivots.append(c)
        r += 1
    R[np.abs(R) < 1e-12] = 0
    return R, pivots
```

```python
t = np.linspace(-4, 6)
plt.figure()
plt.plot(t, -t / 2, color=GRAY, linewidth=2, label='x + 2y = 0, the null space')
plt.plot(t, (4 - t) / 2, color=BLUE, linewidth=2, label='x + 2y = 4, all solutions')
arrow((4, 0), ORANGE, label='one particular solution')
arrow((-2, 1), BLACK, start=(4, 0), label='plus a null vector')
plt.grid(True); plt.axis('equal'); plt.xlim(-4, 6); plt.ylim(-3, 4); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x = x_p + x_n, \qquad A x_p = b, \quad x_n \in N(A) \tag{1}$$

The solutions are the null space **shifted** by one solution. For $x_p$ set the free variables to zero.

## Compute

```python
A = np.array([[1, 2, 2, 2], [2, 4, 6, 8], [3, 6, 8, 10]])
b = np.array([1, 5, 6])
R, pivots = rref(np.column_stack([A, b]))
print(showm(R))
particular = np.zeros(4)
for i, p in enumerate(pivots):
    particular[p] = R[i, 4]
N = special_solutions(A)
print('particular: ' + show(particular, 2))
print('null space:\n' + showm(N))
```

```text
[ 1  2  0  -2   -2 ]
[ 0  0  1   2  1.5 ]
[ 0  0  0   0    0 ]
particular: [-2 0 1.5 0]
null space:
[ -2   2 ]
[  1   0 ]
[  0  -2 ]
[  0   1 ]
```

## Check

```python
rng = np.random.default_rng(8)
for k in range(100):
    s, u = rng.standard_normal(2)
    x = particular + s * N[:, 0] + u * N[:, 1]
    check(np.linalg.norm(A @ x - b) < 1e-10, 'a solution')
check(np.linalg.norm(particular - [-2, 0, 1.5, 0]) < 1e-12, 'particular')
print('100 random members all solve the system')
```

```text
100 random members all solve the system
```

### Answer

$x = (-2, 0, 1.5, 0) + s(-2,1,0,0) + u(2,0,-2,1)$.

## Limits

There are solutions only if $b_3 = b_1 + b_2$ here, because row 3 is row 1 plus row 2.

## Exercises

1. Is the particular solution unique?
2. When is the solution unique?

### Solutions

1. No: any solution can play the role.
2. When $N(A) = \{0\}$ and $b \in C(A)$.

## Summary

- Complete solution = one solution + the null space.
- The set is a flat, not necessarily through the origin.
