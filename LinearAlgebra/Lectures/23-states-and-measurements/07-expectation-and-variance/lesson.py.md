# 23.7 Expectation and variance

**Question.** What is the average of $Z$ over many measurements of $\cos\frac\theta2|0\rangle+\sin\frac\theta2|1\rangle$, and how much do results scatter?

**You need:** 23.6, 16.3. **You get:** averages as quadratic forms.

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
th = np.linspace(0, 180, 181)
mean = np.cos(np.radians(th))
spread = np.abs(np.sin(np.radians(th)))
plt.figure(figsize=(8, 4.5))
plt.fill_between(th, mean - spread, mean + spread, color=BLUE, alpha=0.2)
plt.plot(th, mean, color=BLUE, linewidth=2, label='<Z> with ± one standard deviation')
plt.xlabel('θ, degrees'); plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$\langle A\rangle = \langle\psi|A|\psi\rangle, \qquad \Delta A^2 = \langle A^2\rangle - \langle A\rangle^2 \tag{1}$$

The variance is zero exactly on the eigenvectors. For $Z$: $\langle Z\rangle = \cos\theta$, $\Delta Z = |\sin\theta|$.

## Compute

```python
Z = np.array([[1, 0], [0, -1]])
t = np.radians(60)
psi = np.array([np.cos(t / 2), np.sin(t / 2)])
m1 = np.vdot(psi, Z @ psi).real
m2 = np.vdot(psi, Z @ Z @ psi).real
print(f'<Z> = {num(m1)}, ΔZ = {num(np.sqrt(m2 - m1 * m1))}')
rng = np.random.default_rng(11)
shots = np.where(rng.random(20000) < abs(psi[0]) ** 2, 1.0, -1.0)
print(f'sampled: mean {num(shots.mean(), 3)}, deviation {num(shots.std(), 3)}')
```

```text
<Z> = 0.5, ΔZ = 0.866
sampled: mean 0.508, deviation 0.861
```

## Check

```python
check(abs(m1 - 0.5) < 1e-12 and abs(np.sqrt(m2 - m1 * m1) - np.sqrt(3) / 2) < 1e-12, 'formulae')
check(abs(shots.mean() - m1) < 0.02, 'sampling agrees')
print('mean cos θ')
```

```text
mean cos θ
```

### Answer

The average is $\cos\theta$, the standard deviation $|\sin\theta|$.

## Limits

The average need not be a possible result: here results are only $\pm1$.

## Exercises

1. $\langle X\rangle$ for this state?
2. $\Delta Z$ on $|0\rangle$?

### Solutions

1. $\sin\theta$.
2. 0.

## Summary

- Averages are $\langle\psi|A|\psi\rangle$.
