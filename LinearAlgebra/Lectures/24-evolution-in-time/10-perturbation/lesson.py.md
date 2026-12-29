# 24.10 Perturbation theory

**Question.** How does a small coupling $\epsilon$ shift the levels of $\mathrm{diag}(1, 3)$?

**You need:** 16.8, 24.4. **You get:** eigenvalues near known ones.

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
```

```python
eps = np.linspace(0, 1.5, 100)

def levels(e):
    return np.linalg.eigvalsh(np.array([[1, e], [e, 3]]))[::-1]

plt.figure(figsize=(8, 5))
plt.plot(eps, [levels(e)[0] for e in eps], color=BLUE, linewidth=2, label='exact')
plt.plot(eps, [levels(e)[1] for e in eps], color=BLUE, linewidth=2)
plt.plot(eps, 3 + eps * eps / 2, '--', color=ORANGE, label='second order')
plt.plot(eps, 1 - eps * eps / 2, '--', color=ORANGE)
plt.xlabel('coupling ε'); plt.ylabel('energy'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

For $H = H_0 + \epsilon V$ with non-degenerate levels $E_n^0$:

$$E_n \approx E_n^0 + \epsilon V_{nn} + \epsilon^2\sum_{m\ne n}\frac{|V_{mn}|^2}{E_n^0 - E_m^0} \tag{1}$$

Here $E \approx 1 - \epsilon^2/2$ and $3 + \epsilon^2/2$: **levels repel**.

## Compute

```python
for e in (0.1, 0.5, 1.5):
    print(f'ε = {e}: exact {num(levels(e)[1], 5)}, second order {num(1 - e * e / 2, 5)}')
```

```text
ε = 0.1: exact 0.99501, second order 0.995
ε = 0.5: exact 0.88197, second order 0.875
ε = 1.5: exact 0.19722, second order -0.125
```

## Check

```python
check(abs(levels(0.1)[1] - (1 - 0.005)) < 1e-4, 'good for small coupling')
check(abs(levels(1.5)[1] - (1 - 1.125)) > 0.1, 'poor for large coupling')
print('levels repel')
```

```text
levels repel
```

### Answer

The lower moves down and the upper up, both by about $\epsilon^2/2$.

## Limits

The series needs $\epsilon|V_{mn}|$ small against the level spacing; degenerate levels need diagonalising $V$ among them first.

## Exercises

1. First-order shift here, and why?
2. Exact eigenvalues?

### Solutions

1. Zero: $V$ has zero diagonal.
2. $2 \pm \sqrt{1+\epsilon^2}$.

## Summary

- Small couplings shift levels by computable amounts.
