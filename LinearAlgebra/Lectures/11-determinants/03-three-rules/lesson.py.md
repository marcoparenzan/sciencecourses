# 11.3 Three rules that fix the determinant

**Question.** Where does $ad - bc$ come from?

**You need:** 11.1, 11.2. **You get:** the determinant from three properties.

## The picture

Linearity in one column: parallelograms with a common side add their areas.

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
```

```python
a, b, c = np.array([3, 0]), np.array([1, 1.5]), np.array([0.5, 1])
plt.figure()
plt.fill([0, a[0], a[0] + b[0], b[0]], [0, a[1], a[1] + b[1], b[1]], color=BLUE, alpha=0.3, label='on a, b')
plt.fill([b[0], a[0] + b[0], a[0] + b[0] + c[0], b[0] + c[0]], [b[1], b[1], b[1] + c[1], b[1] + c[1]], color=ORANGE, alpha=0.3, label='on a, c, stacked')
arrow(a, BLACK); arrow(b, BLUE); arrow(c, ORANGE, start=b)
arrow(b + c, '#1b9e5a', label='b + c')
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left'); plt.xlim(-1, 6); plt.ylim(-0.5, 4)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

1. $\det I = 1$.
2. Exchanging two rows changes the sign.
3. It is linear in each row separately.

From these, $(a, b) = a\,e_1 + b\,e_2$ and $(c,d) = c\,e_1 + d\,e_2$ expand into four terms; those with a repeated row vanish (by rule 2), and

$$\det = ad\cdot\det I + bc\cdot\det\begin{bmatrix}0&1\\1&0\end{bmatrix} = ad - bc \tag{1}$$

## Compute

```python
def D(u, v):
    return u[0] * v[1] - u[1] * v[0]

total = b + c
print(f'D(a, b) = {num(D(a, b))}, D(a, c) = {num(D(a, c))}, D(a, b + c) = {num(D(a, total))}')
print(f'D(a, a) = {num(D(a, a))}')
```

```text
D(a, b) = 4.5, D(a, c) = 3, D(a, b + c) = 7.5
D(a, a) = 0
```

## Check

```python
check(D(a, total) == D(a, b) + D(a, c) and D(a, a) == 0 and D([1, 0], [0, 1]) == 1, 'the three rules')
print('rules hold')
```

```text
rules hold
```

### Answer

It is the only function of the rows with the three properties.

## Limits

Linear in **each row**, not in the matrix: $\det(A+B) \ne \det A + \det B$, and $\det(2A) = 2^n\det A$.

## Exercises

1. Why is the determinant zero with two equal rows?
2. Does adding a multiple of one row to another change it?

### Solutions

1. Exchanging them changes the sign and nothing else.
2. No: by linearity the extra term has two equal rows.

## Summary

- Normalised, alternating, linear in each row.
