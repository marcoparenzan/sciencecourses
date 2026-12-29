# 22.2 Covariance

**Question.** Do height and weight go together, and how strongly?

**You need:** 22.1, 16.4. **You get:** the covariance matrix as an ellipse.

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
rng = np.random.default_rng(16)
data = []
for i in range(300):
    h = 170 + 8 * rng.standard_normal()
    data.append([h, 68 + 0.8 * (h - 170) + 5 * rng.standard_normal()])
data = np.array(data)
mean_h, mean_w = data.mean(axis=0)
X = data - data.mean(axis=0)
C = X.T @ X / 299
w, Q = eig_sorted(C)
w, Q = w.real, Q.real
t = np.linspace(0, 2 * np.pi, 200)
ellipse = Q @ np.array([2 * np.sqrt(w[0]) * np.cos(t), 2 * np.sqrt(w[1]) * np.sin(t)])
plt.figure(figsize=(6, 6))
plt.plot(data[:, 0], data[:, 1], 'o', color=GRAY, markersize=3)
plt.plot(mean_h + ellipse[0], mean_w + ellipse[1], color=BLUE, linewidth=2, label='two standard deviations')
plt.xlabel('height, cm'); plt.ylabel('weight, kg'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $X$ centred,

$$C = \frac{X^\mathsf{T}X}{n - 1}, \qquad r = \frac{C_{12}}{\sqrt{C_{11}C_{22}}} \tag{1}$$

$C$ is symmetric and positive semidefinite; its eigenvectors are the axes of the cloud.

## Compute

```python
r = C[0, 1] / np.sqrt(C[0, 0] * C[1, 1])
print('C =\n' + showm(C, 2))
print(f'correlation {num(r, 3)}')
```

```text
C =
[ 61.35  50.46 ]
[ 50.46  65.35 ]
correlation 0.797
```

## Check

```python
check(w[1] > 0, 'positive definite')
check(0.7 < r < 0.85, 'strong positive, near the value built in')
print('they go together')
```

```text
they go together
```

### Answer

Yes: the correlation is about 0.8, the cosine of the angle between the centred columns.

## Limits

Invented data. Correlation sees straight-line association only, and says nothing about causes.

## Exercises

1. $C$ for independent variables?
2. Correlation if weight is in pounds?

### Solutions

1. Nearly diagonal.
2. Unchanged.

## Summary

- Covariance is the shape of the cloud.
