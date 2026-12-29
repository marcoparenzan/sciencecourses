# 25.1 The tensor product

**Question.** How many amplitudes describe 10 qubits?

**You need:** 18.1, 3.4. **You get:** how systems are put together.

## The picture

The product of two states is a table of all products of their amplitudes.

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
```

```python
a = np.array([0.6, 0.8])
b = np.array([1, 2, 2]) / 3
table = np.outer(a, b)
plt.figure(figsize=(7, 4))
plt.imshow(table, extent=(0, 3, 0, 2), interpolation='nearest', aspect='auto')
plt.xlabel('state of B'); plt.ylabel('state of A'); plt.title('amplitudes of the pair'); plt.colorbar()
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Rule 5.** The space of two systems is the tensor product:

$$|a\rangle\otimes|b\rangle = (a_1b_1, a_1b_2, \dots, a_2b_1, \dots), \qquad \dim = \dim A \cdot \dim B \tag{1}$$

So $n$ qubits need $2^n$ amplitudes.

## Compute

```python
pair = np.kron(a, b)
mantissa, exponent = f'{2.0 ** 50:.1E}'.split('E')
print(f'a⊗b = {show(pair, 3)}')
print(f'10 qubits: {2 ** 10} amplitudes; 50 qubits: {mantissa}E{int(exponent)}')
```

```text
a⊗b = [0.2 0.4 0.4 0.267 0.533 0.533]
10 qubits: 1024 amplitudes; 50 qubits: 1.1E15
```

## Check

```python
check(len(pair) == 6 and abs(np.linalg.norm(pair) - 1) < 1e-12, 'a unit vector of length 6')
check(abs(pair[4] - a[1] * b[1]) < 1e-12, 'ordering')
print('1024 amplitudes for 10 qubits')
```

```text
1024 amplitudes for 10 qubits
```

### Answer

$2^{10} = 1024$.

## Limits

Most vectors of the product space are *not* of the form $a\otimes b$: that is entanglement.

## Exercises

1. $|1\rangle\otimes|0\rangle$ as a vector.
2. Dimension of three qutrits?

### Solutions

1. $(0,0,1,0)$.
2. 27.

## Summary

- Dimensions multiply, they do not add.
