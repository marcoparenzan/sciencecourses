# 15.11 e^(A+B) is not e^A·e^B

**Question.** When does the exponential of a sum split?

**You need:** 15.5, 3.4. **You get:** the price of not commuting.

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
from scipy.linalg import expm
A, B = np.array([[0, 1], [0, 0]]), np.array([[0, 0], [-1, 0]])
square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
plt.figure(figsize=(6, 6))
for M, color, label in ((expm(A + B), BLUE, 'e^(A+B)'), (expm(A) @ expm(B), ORANGE, 'e^A e^B')):
    image = M @ square
    plt.fill(image[0], image[1], color=color, alpha=0.3, label=label)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

If $AB = BA$ then $e^{A+B} = e^Ae^B$. Otherwise the second-order terms differ:

$$e^{tA}e^{tB} - e^{t(A+B)} = \tfrac{t^2}{2}(AB - BA) + O(t^3) \tag{1}$$

But in the limit of small alternating steps (Trotter):

$$e^{A+B} = \lim_{n\to\infty}\big(e^{A/n}e^{B/n}\big)^n \tag{2}$$

## Compute

```python
print('e^(A+B) =\n' + showm(expm(A + B), 3))
print('e^A e^B =\n' + showm(expm(A) @ expm(B), 3))

def gap(n):
    return np.abs(np.linalg.matrix_power(expm(1.0 / n * A) @ expm(1.0 / n * B), n) - expm(A + B)).max()

for n in (1, 10, 100):
    print(f'n = {n}: largest difference {num(gap(n))}')
```

```text
e^(A+B) =
[   0.54  0.841 ]
[ -0.841   0.54 ]
e^A e^B =
[  0  1 ]
[ -1  1 ]
n = 1: largest difference 0.5403
n = 10: largest difference 0.0425
n = 100: largest difference 0.0042
```

## Check

```python
check(gap(1) > 0.3, 'not equal')
check(gap(1000) < 1e-3, 'Trotter limit')
print('equal only in the limit, or when they commute')
```

```text
equal only in the limit, or when they commute
```

### Answer

When $A$ and $B$ commute.

## Limits

Commuting is sufficient, not necessary.

## Exercises

1. Is $e^{A}e^{-A} = I$?
2. $e^{2I + B}$?

### Solutions

1. Yes: $A$ commutes with $-A$.
2. $e^2 e^B$.

## Summary

- Order matters in the exponent too.
