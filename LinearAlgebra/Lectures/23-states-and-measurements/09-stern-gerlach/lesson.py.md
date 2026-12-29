# 23.9 Spin and the Stern-Gerlach experiment

**Question.** Atoms leave a magnet "spin up", then pass a second magnet tilted by $\theta$. What fraction goes up again?

**You need:** 23.5, 23.6. **You get:** spin measurements along any direction.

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
th = np.linspace(0, 180, 181)
plt.figure(figsize=(8, 4.5))
plt.plot(th, np.cos(np.radians(th) / 2) ** 2, color=BLUE, linewidth=2, label='quantum: cos²(θ/2)')
plt.plot(th, 1 - th / 180, '--', color=GRAY, label='a naive straight line')
plt.xlabel('tilt θ, degrees'); plt.ylabel('fraction up'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The spin along the unit direction $n$ is $S_n = \tfrac\hbar2(n_xX + n_yY + n_zZ)$, with eigenvalues $\pm\hbar/2$. The up state along $n$ is the Bloch point $n$, so

$$p(\text{up}) = |\langle n|0\rangle|^2 = \cos^2\tfrac\theta2 = \frac{1 + \cos\theta}{2} \tag{1}$$

## Compute

```python
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
t = np.radians(60)
Sn = np.sin(t) * X + np.cos(t) * Z
w, V = eig_sorted(Sn)
w = w.real
p = abs(np.vdot(V[:, 0], np.array([1, 0]))) ** 2
print(f'eigenvalues (in units ħ/2) {show(w, 2)}, fraction up {num(p)}')
```

```text
eigenvalues (in units ħ/2) [1 -1], fraction up 0.75
```

## Check

```python
check(abs(p - 0.75) < 1e-9, 'cos^2 30')
check(abs(w[0] - 1) < 1e-9 and abs(w[1] + 1) < 1e-9, 'two spots')
print('three quarters')
```

```text
three quarters
```

### Answer

$\cos^2(\theta/2)$: for $60^\circ$, three quarters.

## Limits

This is spin one half. Larger spins give more spots and larger matrices.

## Exercises

1. Second magnet at $90^\circ$?
2. Up along $z$, then $x$, then $z$ again: fraction up in the last?

### Solutions

1. Half.
2. Half: the $x$ measurement forgot $z$.

## Summary

- A magnet asks "up or down along this direction?" and only those two answers exist.
