# 21.5 Markov chains

**Question.** A walker on three rooms moves at random. Where is it in the long run?

**You need:** 13.1, 14.2. **You get:** stochastic matrices and the steady state.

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
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
P = np.array([[0, 0.5, 0.25], [0.5, 0, 0.25], [0.5, 0.5, 0.5]])
p = np.array([1.0, 0, 0])
history = [p]
for k in range(10):
    p = P @ p
    history.append(p)
history = np.array(history)
step = np.arange(len(history))
plt.figure(figsize=(8, 4.5))
for i, color in enumerate([BLUE, ORANGE, GREEN]):
    plt.plot(step, history[:, i], 'o-', color=color, label=f'room {i + 1}')
plt.xlabel('steps'); plt.ylabel('probability'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Columns of $P$ are non-negative and sum to 1. Then 1 is an eigenvalue, all others have $|\lambda| \le 1$, and if every state can reach every other without a fixed period

$$P^kp \to \pi, \qquad P\pi = \pi \tag{1}$$

## Compute

```python
steady = special_solutions(P - np.eye(3))[:, 0]
steady = steady / steady.sum()
print(f'steady state {show(steady, 4)}')
print(f'eigenvalues {cx(eig_sorted(P)[0], 3)}')
```

```text
steady state [0.25 0.25 0.5]
eigenvalues [1  0  -0.5]
```

## Check

```python
check(np.abs(steady - np.array([0.25, 0.25, 0.5])).max() < 1e-9, '1/4 1/4 1/2')
check(np.linalg.norm(history[-1] - steady) < 0.01, 'approached')
print('independent of the start')
```

```text
independent of the start
```

### Answer

In the third room half the time, in each of the others a quarter.

## Limits

A periodic chain oscillates and never settles; a disconnected one has several steady states.

## Exercises

1. Steady state of a symmetric $P$?
2. What sets the speed of convergence?

### Solutions

1. Uniform.
2. The second largest $|\lambda|$.

## Summary

- The long run is an eigenvector.
