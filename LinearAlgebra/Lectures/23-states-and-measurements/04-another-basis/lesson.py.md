# 23.4 Measuring in another basis

**Question.** $|+\rangle$ gives random results in the $0/1$ basis. In which basis is it certain?

**You need:** 23.3, 8.3. **You get:** that randomness depends on the question asked.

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
```

```python
s = np.sqrt(0.5)
angle = np.linspace(0, 180, 181)
psi = np.array([s, s])
plt.figure(figsize=(8, 4))
plt.plot(angle, (np.cos(np.radians(angle)) * psi[0] + np.sin(np.radians(angle)) * psi[1]) ** 2, color=BLUE, linewidth=2)
plt.xlabel('angle of the first measurement axis, degrees'); plt.ylabel('probability of the first outcome')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For another orthonormal basis $|u_k\rangle$:

$$p_k = |\langle u_k|\psi\rangle|^2 \tag{1}$$

a change of basis $U^\dagger\psi$, then the Born rule.

## Compute

```python
U = np.array([[s, s], [s, -s]])
plus = np.array([s, s])
coordinates = U.conj().T @ plus
print(f'in the 0/1 basis:  {show(np.abs(plus) ** 2, 2)}')
print(f'in the +/- basis:  {show(np.abs(coordinates) ** 2, 2)}')
```

```text
in the 0/1 basis:  [0.5 0.5]
in the +/- basis:  [1 0]
```

## Check

```python
check(abs(abs(coordinates[0]) - 1) < 1e-12 and abs(coordinates[1]) < 1e-12, 'certain')
print('certain in the +/- basis')
```

```text
certain in the +/- basis
```

### Answer

In the basis $|+\rangle, |-\rangle$: there it gives $+$ every time.

## Limits

No basis makes *every* state certain, and no state is certain in all bases.

## Exercises

1. Measure $|0\rangle$ in the $\pm$ basis.
2. Then measure the result in $0/1$.

### Solutions

1. Half and half.
2. Half and half: the first measurement erased the information.

## Summary

- A measurement is a choice of orthonormal basis.
