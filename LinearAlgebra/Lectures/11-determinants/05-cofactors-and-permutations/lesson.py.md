# 11.5 Cofactors and the permutation formula

**Question.** Is there a formula for the determinant without any division?

**You need:** 11.3. **You get:** the expansion by cofactors and the sum over permutations.

## The picture

The six terms of a 3×3 determinant pick one entry from each row and column:

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def sci(x):
    """A number as 1.23E-4, with at most two decimals."""
    mantissa, exponent = f'{x:.2E}'.split('E')
    return f"{mantissa.rstrip('0').rstrip('.')}E{int(exponent):+d}"
```

```python
perms = [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [2, 1, 0], [1, 0, 2]]
plt.figure(figsize=(12, 6))
for k in range(6):
    plt.subplot(2, 3, k + 1)
    cells = [[(1.0 if k < 3 else -1.0) if perms[k][i] == j else 0 for j in range(3)] for i in range(3)]
    plt.imshow(cells, extent=(0, 3, 0, 3), vmin=-2, vmax=2, interpolation='nearest', aspect='auto')
    plt.title('+' if k < 3 else '-')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\det A = \sum_{\sigma} \operatorname{sign}(\sigma)\, a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)} \tag{1}$$

$n!$ terms. Grouping them by the first row gives the **cofactor expansion**:

$$\det A = \sum_j (-1)^{1+j} a_{1j}\det M_{1j} \tag{2}$$

where $M_{1j}$ is $A$ without row 1 and column $j$.

## Compute

```python
def cofactor(m):
    n = m.shape[0]
    if n == 1:
        return m[0, 0]
    total = 0
    for j in range(n):
        minor = m[1:][:, [c for c in range(n) if c != j]]
        total += (1 if j % 2 == 0 else -1) * m[0, j] * cofactor(minor)
    return total

A = np.array([[1, 2, 1], [3, 8, 1], [0, 4, 1]])
total = 0
for k in range(6):
    total += (1 if k < 3 else -1) * A[0, perms[k][0]] * A[1, perms[k][1]] * A[2, perms[k][2]]
print(f'six terms: {total}, cofactors: {cofactor(A)}')
factorial = 1.0
for n in range(1, 21):
    factorial *= n
    if n % 5 == 0:
        print(f'n = {n:2d}: {sci(factorial)} terms')
```

```text
six terms: 10, cofactors: 10
n =  5: 1.2E+2 terms
n = 10: 3.63E+6 terms
n = 15: 1.31E+12 terms
n = 20: 2.43E+18 terms
```

## Check

```python
check(total == 10 and cofactor(A) == 10, '10')
print('agrees with elimination')
```

```text
agrees with elimination
```

### Answer

Yes, (1), but with $n!$ terms it is useless for computing beyond small sizes.

## Limits

$20! \approx 2.4\cdot10^{18}$: years of computing, against a few thousand operations by elimination.

## Exercises

1. Which row should one expand along?
2. Does (1) show that integer matrices have integer determinants?

### Solutions

1. Any; choose one with many zeros (with the right signs).
2. Yes.

## Summary

- Permutations define it; elimination computes it.
