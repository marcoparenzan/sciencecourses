# 25.2 Operators on composite systems

**Question.** How does one write "apply $X$ to the first qubit only"?

**You need:** 25.1. **You get:** Kronecker products of matrices.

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
```

```python
X = np.array([[0, 1], [1, 0]])
H = np.array([[1, 1], [1, -1]])
I2 = np.eye(2)
shown = [('X ⊗ I', np.kron(X, I2)), ('I ⊗ X', np.kron(I2, X)), ('H ⊗ H', np.kron(H, H))]
plt.figure(figsize=(10, 3.5))
for k in range(3):
    plt.subplot(1, 3, k + 1)
    title, M = shown[k]
    plt.imshow(M, extent=(0, 4, 0, 4), interpolation='nearest', aspect='auto', vmin=-1, vmax=1)
    plt.axis('equal'); plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$(A\otimes B)(a\otimes b) = (Aa)\otimes(Bb), \qquad (A\otimes B)(C\otimes D) = AC\otimes BD \tag{1}$$

"On the first only" is $A\otimes I$; on the second $I\otimes B$. They always commute.

## Compute

```python
print('X ⊗ I =\n' + showm(np.kron(X, I2)))
moved = np.kron(X, I2) @ np.array([1, 0, 0, 0])
print(f'(X ⊗ I)|00> = {show(moved, 0)}')
```

```text
X ⊗ I =
[ 0  0  1  0 ]
[ 0  0  0  1 ]
[ 1  0  0  0 ]
[ 0  1  0  0 ]
(X ⊗ I)|00> = [0 0 1 0]
```

## Check

```python
check(np.array_equal(moved, [0, 0, 1, 0]), '|10>')
left = np.kron(X, I2) @ np.kron(I2, H)
right = np.kron(I2, H) @ np.kron(X, I2)
check(np.all(left - right == 0) and np.all(left - np.kron(X, H) == 0), 'they commute')
print('X ⊗ I')
```

```text
X ⊗ I
```

### Answer

As the $4\times4$ matrix $X\otimes I$.

## Limits

A two-qubit gate like CNOT is not of the form $A\otimes B$.

## Exercises

1. $\operatorname{tr}(A\otimes B)$?
2. Eigenvalues of $Z\otimes Z$?

### Solutions

1. $\operatorname{tr}A\,\operatorname{tr}B$.
2. $1, -1, -1, 1$.

## Summary

- Local operations are $A\otimes I$ and $I\otimes B$.
