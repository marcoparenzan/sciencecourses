# 23.3 Amplitudes and the Born rule

**Question.** A qubit is in $0.6|0\rangle + 0.8i|1\rangle$. What does measuring it give?

**You need:** 23.2, 9.3. **You get:** probabilities from amplitudes.

## The picture

Simulate a thousand measurements.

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
psi = np.array([0.6, 0.8j])
rng = np.random.default_rng(10)
shots = 1000
ones = int(np.sum(rng.random(shots) < abs(psi[1]) ** 2))
plt.figure(figsize=(6, 4))
plt.bar([0, 1], [(shots - ones) / shots, ones / shots], color=BLUE, label='1000 shots')
plt.plot([0, 1], [0.36, 0.64], 'o', color=BLACK, markersize=10, label='Born rule')
plt.ylim(0, 0.9); plt.xlabel('outcome'); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Rule 2.** Measuring in the basis $|k\rangle$ gives outcome $k$ with probability

$$p_k = |\langle k|\psi\rangle|^2 \tag{1}$$

and the state becomes $|k\rangle$ afterwards. The probabilities add to 1 because $|\psi\rangle$ has length 1 (Pythagoras).

## Compute

```python
print(f'p0 = {num(abs(psi[0]) ** 2, 2)}, p1 = {num(abs(psi[1]) ** 2, 2)}')
print(f'observed frequency of 1: {num(ones / shots, 3)}')
```

```text
p0 = 0.36, p1 = 0.64
observed frequency of 1: 0.651
```

## Check

```python
check(abs(np.linalg.norm(psi) ** 2 - 1) < 1e-12, 'normalised')
check(abs(ones / shots - 0.64) < 0.05, 'frequency near the probability')
print('0 with 36 %, 1 with 64 %')
```

```text
0 with 36 %, 1 with 64 %
```

### Answer

0 with probability 0.36, 1 with probability 0.64, at random each time.

## Limits

One measurement gives one bit and destroys the rest: $\alpha$ and $\beta$ cannot be read from a single copy.

## Exercises

1. Measure again at once: what?
2. Probabilities for $(1+i)|0\rangle/2 + |1\rangle/\sqrt2$?

### Solutions

1. The same outcome.
2. Both $\tfrac12$.

## Summary

- Probability is the squared modulus of the amplitude.
