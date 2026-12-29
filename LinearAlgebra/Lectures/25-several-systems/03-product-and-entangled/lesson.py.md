# 25.3 Product states and entangled states

**Question.** Is $(|00\rangle + |11\rangle)/\sqrt2$ a state of qubit A together with a state of qubit B?

**You need:** 25.1, 11.1. **You get:** the test for entanglement.

## The picture

Arrange the four amplitudes in a $2\times2$ table. A product state has a table of rank 1.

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
```

```python
s = np.sqrt(0.5)
product = np.outer([s, s], [1.0, 0])
bell = np.array([[s, 0], [0, s]])
plt.figure(figsize=(8, 3.5))
plt.subplot(1, 2, 1); plt.imshow(product, extent=(0, 2, 0, 2), interpolation='nearest', aspect='auto', vmin=0, vmax=1); plt.axis('equal'); plt.title('product: rank 1')
plt.subplot(1, 2, 2); plt.imshow(bell, extent=(0, 2, 0, 2), interpolation='nearest', aspect='auto', vmin=0, vmax=1); plt.axis('equal'); plt.title('entangled: rank 2')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$|\psi\rangle = \sum_{ij} c_{ij}|i\rangle|j\rangle \text{ is a product} \iff c_{ij} = a_ib_j \iff \operatorname{rank}C = 1 \tag{1}$$

For two qubits: $\det C = 0$.

## Compute

```python
print(f'det of the product table {num(np.linalg.det(product), 3)}, of the Bell table {num(np.linalg.det(bell), 3)}')
```

```text
det of the product table 0, of the Bell table 0.5
```

## Check

```python
check(np.linalg.matrix_rank(product) == 1 and np.linalg.matrix_rank(bell) == 2, 'ranks')
print('entangled')
```

```text
entangled
```

### Answer

No: its table has rank 2, so no $a$ and $b$ give it.

## Limits

This test is for pure states of two parts; for mixtures and many parts it is much harder.

## Exercises

1. Is $(|00\rangle+|01\rangle+|10\rangle+|11\rangle)/2$ entangled?
2. And with a minus on $|11\rangle$?

### Solutions

1. No: $|+\rangle|+\rangle$.
2. Yes: the determinant is not zero.

## Summary

- Entangled = amplitude table of rank above 1.
