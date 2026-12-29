# 15.8 Oscillators and coupled oscillators

**Question.** Two equal masses on three equal springs: at which frequencies can they swing in step?

**You need:** 15.6, 13.1. **You get:** normal modes.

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
from scipy.integrate import solve_ivp
K = np.array([[2, -1], [-1, 2]])
values, modes = eig_sorted(K)
values, modes = values.real, modes.real
t = np.linspace(0, 20, 400)
w1, w2 = np.sqrt(values[1]), np.sqrt(values[0])
first = 0.5 * (np.cos(w1 * t) + np.cos(w2 * t))
second = 0.5 * (np.cos(w1 * t) - np.cos(w2 * t))
plt.figure(figsize=(9, 4.5))
plt.plot(t, first, color=BLUE, label='mass 1'); plt.plot(t, second, color=ORANGE, label='mass 2')
plt.xlabel('t'); plt.legend(loc='lower right'); plt.title('push mass 1: the energy travels')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With unit masses and springs:

$$x'' = -Kx, \qquad K = \begin{bmatrix}2&-1\\-1&2\end{bmatrix} \tag{1}$$

Try $x = v\cos\omega t$: then $Kv = \omega^2 v$. Frequencies are square roots of eigenvalues, shapes are eigenvectors.

## Compute

```python
print(f'omega = {num(w1)} and {num(w2)}')
print('modes (columns):\n' + showm(modes))
```

```text
omega = 1 and 1.7321
modes (columns):
[  0.7071  0.7071 ]
[ -0.7071  0.7071 ]
```

## Check

```python
check(abs(w1 - 1) < 1e-9 and abs(w2 - np.sqrt(3)) < 1e-9, '1 and sqrt 3')
run = solve_ivp(lambda s, y: [y[2], y[3], -2 * y[0] + y[1], y[0] - 2 * y[1]], (0, 10), [1, 0, 0, 0], rtol=1e-9, atol=1e-12)
check(abs(run.y[0][-1] - 0.5 * (np.cos(10 * w1) + np.cos(10 * w2))) < 1e-3, 'two modes added')
print('two normal modes')
```

```text
two normal modes
```

### Answer

At $\omega = 1$ (together) and $\omega = \sqrt3$ (opposite).

## Limits

Real oscillators are damped and, for large swings, not linear.

## Exercises

1. Which mode does not stretch the middle spring?
2. How many modes for ten masses?

### Solutions

1. The one where both move together.
2. Ten.

## Summary

- A coupled system is independent oscillators seen in another basis.
