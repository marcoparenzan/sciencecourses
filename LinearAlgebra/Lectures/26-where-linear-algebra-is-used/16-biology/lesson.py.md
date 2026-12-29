# 26.16 Biology and populations

**Question.** Young, adult and old animals reproduce and survive at given rates. Does the population grow?

**You need:** 13.2, 13.8, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Age-structured populations | Leslie matrix | dominant eigenvalue (13.8) |
| Spread of an epidemic at its start | next-generation matrix | spectral radius (14.4) |
| Networks of genes and metabolism | stoichiometric matrix | null space (7.2) |
| Comparing many measurements | samples × genes | principal components (17.5) |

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
L = np.array([[0, 1.5, 1], [0.6, 0, 0], [0, 0.8, 0]])
x = [np.array([100.0, 0, 0])]
for k in range(20):
    x.append(L @ x[-1])
history = np.array(x)
year = np.arange(len(x))
plt.figure(figsize=(8, 4.5))
for i, color, label in ((0, BLUE, 'young'), (1, ORANGE, 'adult'), (2, GREEN, 'old')):
    plt.plot(year, history[:, i], color=color, label=label)
plt.xlabel('years'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x_{k+1} = L x_k, \qquad L = \begin{bmatrix}0&1.5&1\\0.6&0&0\\0&0.8&0\end{bmatrix} \tag{1}$$

The first row holds births, the lower diagonal survival. The largest eigenvalue is the growth factor; its eigenvector the stable age mix.

## Compute

```python
w, V = eig_sorted(L)
mix = V[:, 0].real
mix = mix / mix.sum()
print(f'growth factor {num(w[0].real)}')
print(f'stable mix {show(mix, 3)}')
```

```text
growth factor 1.1481
stable mix [0.53 0.277 0.193]
```

## Check

```python
check(1.14 < w[0].real < 1.16 and abs(w[0].imag) < 1e-9, 'about 1.15')
last = x[-1] / x[-2]
check(np.abs(last - w[0].real).max() < 0.01, 'the simulation settles to that factor')
print('growing')
```

```text
growing
```

### Answer

Yes, by about 15 % a year once the age mix has settled.

## Limits

Constant rates: no limit of food or space.
