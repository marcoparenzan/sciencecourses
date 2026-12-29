# 17.10 SVD against eigenvalues

**Question.** Can a matrix with both eigenvalues zero stretch a vector 10 times?

**You need:** 17.1, 14.5. **You get:** which tool answers which question.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
A = np.array([[0, 10], [0, 0]])
t = np.linspace(0, 2 * np.pi, 400)
image = A @ np.array([np.cos(t), np.sin(t)])
plt.figure(figsize=(8, 3.5))
circle()
plt.plot(image[0], image[1], color=BLUE, linewidth=3, label='image of the circle')
plt.axis('equal'); plt.xlim(-11, 11); plt.ylim(-3, 3); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

| | Eigenvalues | Singular values |
|---|---|---|
| Matrices | square | any |
| One basis or two | one, maybe skew | two, orthonormal |
| Answers | repeated application: $A^k$ | size of one application: $\|A\|$ |

They agree (in absolute value) exactly for normal matrices (18.5).

## Compute

```python
print(f'eigenvalues {cx(np.linalg.eigvals(A))}')
print(f'singular values {show(np.linalg.svd(A)[1], 2)}')
print('A^2 =\n' + showm(A @ A))
```

```text
eigenvalues [0  0]
singular values [10 0]
A^2 =
[ 0  0 ]
[ 0  0 ]
```

## Check

```python
check(np.abs(np.linalg.eigvals(A)).max() < 1e-9 and abs(np.linalg.svd(A)[1][0] - 10) < 1e-9, '0 and 10')
check(np.array_equal(A @ np.array([0, 1]), [10, 0]), 'stretched ten times')
print('eigenvalues do not measure size')
```

```text
eigenvalues do not measure size
```

### Answer

Yes: it sends $(0,1)$ to $(10,0)$, and then everything to zero at the second application.

## Limits

For large non-normal matrices, eigenvalues can badly mislead about short-term behaviour.

## Exercises

1. Which gives the rank reliably?
2. Which decides whether $A^k \to 0$?

### Solutions

1. The singular values.
2. The eigenvalues.

## Summary

- Eigenvalues describe the long run; singular values the single step.
