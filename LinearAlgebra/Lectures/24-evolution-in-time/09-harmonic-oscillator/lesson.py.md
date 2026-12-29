# 24.9 The harmonic oscillator and ladder operators

**Question.** What are the energy levels of a quantum spring?

**You need:** 24.4, 23.8. **You get:** equally spaced levels from matrix algebra.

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
n = 12
a = np.zeros((n, n))
for k in range(1, n):
    a[k - 1, k] = np.sqrt(k)
number = a.T @ a
plt.figure(figsize=(10, 4.5))
plt.subplot(1, 2, 1); plt.imshow(a, extent=(0, n, 0, n), interpolation='nearest', aspect='auto'); plt.axis('equal'); plt.title('lowering operator a')
plt.subplot(1, 2, 2)
for k in range(6):
    plt.plot([0, 1], [k + 0.5, k + 0.5], color=BLUE, linewidth=2)
plt.xlim(-0.5, 1.5); plt.ylim(0, 6.5); plt.title('levels E/ħω')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $H = \hbar\omega(a^\dagger a + \tfrac12)$ and $[a, a^\dagger] = 1$:

$$a|n\rangle = \sqrt n\,|n-1\rangle, \qquad a^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle, \qquad E_n = \hbar\omega(n + \tfrac12) \tag{1}$$

## Compute

```python
H = number + 0.5 * np.eye(n)
E = np.linalg.eigvalsh(H)
print(f'lowest levels {show(E[:5], 2)}')
C = a @ a.T - a.T @ a
print(f'diagonal of [a, a+]: {show(np.diag(C), 2)}')
```

```text
lowest levels [0.5 1.5 2.5 3.5 4.5]
diagonal of [a, a+]: [1 1 1 1 1 1 1 1 1 1 1 -11]
```

## Check

```python
for k in range(5):
    check(abs(E[k] - (k + 0.5)) < 1e-9, 'n + 1/2')
for k in range(n - 1):
    check(abs(C[k, k] - 1) < 1e-9, '[a, a+] = 1 except at the cut')
print('equally spaced')
```

```text
equally spaced
```

### Answer

$\hbar\omega(n + \tfrac12)$: equally spaced, and never zero.

## Limits

The true matrices are infinite; the cut spoils the last diagonal entry, which is $-11$ here. No finite matrices can obey $[a,a^\dagger]=I$, since the trace of a commutator is zero.

## Exercises

1. $a|0\rangle$?
2. Spacing of the levels?

### Solutions

1. 0.
2. $\hbar\omega$.

## Summary

- Ladder operators climb equal steps.
