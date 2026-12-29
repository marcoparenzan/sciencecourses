# 15.7 Phase portraits: nodes, saddles, spirals, centres

**Question.** What kind of motion is $x' = \begin{bmatrix}-0.5&-2\\2&-0.5\end{bmatrix}x$?

**You need:** 15.6, 13.6. **You get:** the four kinds of equilibrium.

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
from scipy.linalg import expm
kinds = [('node', np.array([[-1, 0], [0, -2]])), ('saddle', np.array([[1, 0], [0, -1]])),
         ('spiral', np.array([[-0.5, -2], [2, -0.5]])), ('centre', np.array([[0, -1], [1, 0]]))]
plt.figure(figsize=(8, 8))
for k, (name, A) in enumerate(kinds):
    plt.subplot(2, 2, k + 1)
    step = expm(0.05 * A)
    for a in np.linspace(0, 2 * np.pi, 9)[:8]:
        x = np.array([1.8 * np.cos(a + 0.1), 1.8 * np.sin(a + 0.1)])
        path = [x]
        i = 0
        while i < 80 and np.linalg.norm(x) < 4:
            x = step @ x
            path.append(x)
            i += 1
        plt.plot([p[0] for p in path], [p[1] for p in path], color=BLUE, linewidth=1)
    plt.axis('equal'); plt.xlim(-2.5, 2.5); plt.ylim(-2.5, 2.5); plt.title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The eigenvalues decide:

| Eigenvalues | Portrait |
|---|---|
| real, same sign | node |
| real, opposite signs | saddle |
| $a \pm bi$, $a \ne 0$ | spiral |
| $\pm bi$ | centre |

Stable exactly when every $\operatorname{Re}\lambda < 0$, since $|e^{\lambda t}| = e^{t\,\mathrm{Re}\lambda}$.

## Compute

```python
for name, A in kinds:
    print(f'{name:<7} {cx(eig_sorted(A)[0])}')
```

```text
node    [-1  -2]
saddle  [1  -1]
spiral  [-0.5+2i  -0.5-2i]
centre  [i  -i]
```

## Check

```python
w = eig_sorted(kinds[2][1])[0]
check(abs(w[0].real + 0.5) < 1e-9 and abs(w[0].imag - 2) < 1e-9, '-0.5 +/- 2i')
print('inward spiral')
```

```text
inward spiral
```

### Answer

A stable spiral: it turns at rate 2 and shrinks as $e^{-t/2}$.

## Limits

Repeated and zero eigenvalues give borderline pictures not in the table.

## Exercises

1. Which of the four is unstable here?
2. In terms of the trace, when is a $2\times2$ system with positive determinant stable?

### Solutions

1. The saddle.
2. When the trace is negative.

## Summary

- Real part: grow or decay. Imaginary part: turn.
