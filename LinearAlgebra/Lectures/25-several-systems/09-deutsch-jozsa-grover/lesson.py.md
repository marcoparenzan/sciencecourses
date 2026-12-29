# 25.9 Deutsch-Jozsa and Grover

**Question.** How many queries find one marked item among 64?

**You need:** 25.7, 9.6. **You get:** two algorithms as rotations and interference.

## The picture

Grover is two mirrors, so a rotation.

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
N, marked = 64, 42
state = np.full(N, 1 / np.sqrt(N))
success = [state[marked] ** 2]
for k in range(12):
    state[marked] = -state[marked]
    state = 2 * state.mean() - state
    success.append(state[marked] ** 2)
plt.figure(figsize=(8, 4.5))
plt.plot(np.arange(len(success)), success, 'o-', color=BLUE)
plt.xlabel('queries'); plt.ylabel('probability of the marked item')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Each step reflects in the marked direction, then about the uniform state: two mirrors make a rotation by $2\theta$, with $\sin\theta = 1/\sqrt N$. So

$$p_k = \sin^2\big((2k+1)\theta\big) \tag{1}$$

best near $k = \tfrac\pi4\sqrt N$. **Deutsch-Jozsa**: a Hadamard, one query, a Hadamard tell a constant $f$ from a balanced one, since the amplitude of $|0\rangle$ is the average of $(-1)^{f(x)}$.

## Compute

```python
best = int(np.argmax(success))
print(f'best after {best} queries: {num(success[best])}')

def zero_amplitude(f):
    return sum(1.0 if f(x) == 0 else -1.0 for x in range(8)) / 8

print(f'Deutsch-Jozsa, amplitude of 0: constant {num(zero_amplitude(lambda x: 1))}, balanced {num(zero_amplitude(lambda x: x % 2))}')
```

```text
best after 6 queries: 0.9966
Deutsch-Jozsa, amplitude of 0: constant -1, balanced 0
```

## Check

```python
th = np.arcsin(1 / np.sqrt(N))
for k in range(13):
    check(abs(success[k] - np.sin((2 * k + 1) * th) ** 2) < 1e-12, 'formula')
check(best == 6 and success[best] > 0.99, 'six queries')
check(abs(zero_amplitude(lambda x: 1)) == 1 and zero_amplitude(lambda x: x % 2) == 0, 'one query decides')
print('six instead of about 32')
```

```text
six instead of about 32
```

### Answer

Six, with success above 99 %; an ordinary search needs about 32 on average.

## Limits

The speed-up is quadratic, not exponential, and querying too long makes the result worse.

## Exercises

1. Queries for a million items?
2. What happens at 12 queries here?

### Solutions

1. About $785$.
2. The probability is low again: the rotation has overshot.

## Summary

- Arrange interference so wrong answers cancel.
