# 26.15 Probability and random processes

**Question.** A sunny day is followed by a sunny one 9 times in 10, a rainy one by a sunny one 5 times in 10. In the long run, how many days are sunny?

**You need:** 13.1, 14.2, 14.4.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Weather, queues, board games | transition matrix | powers (14.2) |
| Long-run frequencies | transition matrix | eigenvector for 1 (13.1) |
| Chance of ever reaching a state | part of the transition matrix | solve (5.3) |
| Correlated random numbers | covariance matrix | Cholesky (16.6) |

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
P = np.array([[0.9, 0.5], [0.1, 0.5]])
days = np.arange(0, 11)
plt.figure(figsize=(7, 4.5))
plt.plot(days, [(np.linalg.matrix_power(P, int(k)) @ np.array([1, 0]))[0] for k in days], 'o-', color=BLUE, label='starting sunny')
plt.plot(days, [(np.linalg.matrix_power(P, int(k)) @ np.array([0, 1]))[0] for k in days], 'o-', color=ORANGE, label='starting rainy')
plt.xlabel('days later'); plt.ylabel('probability of sun'); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$p_{k+1} = P p_k, \qquad P = \begin{bmatrix}0.9&0.5\\0.1&0.5\end{bmatrix} \tag{1}$$

Columns sum to 1, so 1 is an eigenvalue; the other is $0.4$, and its part dies out.

## Compute

```python
w, V = eig_sorted(P)
steady = V[:, 0].real
steady = steady / steady.sum()
print(f'eigenvalues {cx(w, 3)}, steady state {show(steady, 4)}')
```

```text
eigenvalues [1  0.4], steady state [0.8333 0.1667]
```

## Check

```python
check(abs(steady[0] - 5.0 / 6) < 1e-9, 'five sixths')
check(abs(w[1].real - 0.4) < 1e-9, '0.4')
print('five days out of six')
```

```text
five days out of six
```

### Answer

Five out of six, whatever today is.

## Limits

A Markov chain remembers only the present; real weather has longer memory.
