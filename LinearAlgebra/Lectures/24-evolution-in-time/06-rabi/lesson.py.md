# 24.6 Rabi oscillations

**Question.** A two-level system is driven slightly off resonance. Can it be flipped completely?

**You need:** 24.3, 24.5. **You get:** how qubits are controlled.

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
t = np.linspace(0, 4 * np.pi, 500)
plt.figure(figsize=(8, 4.5))
for delta, color in ((0, BLUE), (1, ORANGE), (2, GREEN)):
    w = np.sqrt(1 + delta * delta)
    plt.plot(t, np.sin(w * t / 2) ** 2 / (w * w), color=color, linewidth=2, label=f'detuning {delta} Ω')
plt.xlabel('Ω t'); plt.ylabel('probability of flip'); plt.ylim(0, 1.3); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

In the frame turning with the drive, $H = \tfrac12(\Delta Z + \Omega X)$, and from (24.3):

$$p_{0\to1}(t) = \frac{\Omega^2}{\Omega^2+\Delta^2}\sin^2\frac{\sqrt{\Omega^2+\Delta^2}\,t}{2} \tag{1}$$

## Compute

```python
from scipy.linalg import expm
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])

def flip(delta, s):
    return abs((expm(-1j * s / 2 * (delta * Z + X)) @ np.array([1, 0]))[1]) ** 2

print(f'on resonance at Ω t = pi: {num(flip(0, np.pi))}')
print(f'detuned by Ω, best value: {num(flip(1, np.pi / np.sqrt(2)))}')
```

```text
on resonance at Ω t = pi: 1
detuned by Ω, best value: 0.5
```

## Check

```python
check(abs(flip(0, np.pi) - 1) < 1e-9 and abs(flip(1, np.pi / np.sqrt(2)) - 0.5) < 1e-9, '1 and 1/2')
s = 0.0
while s < 10:
    check(flip(1, s) <= 0.5 + 1e-9, 'never more than a half')
    s += 0.7
print('complete only on resonance')
```

```text
complete only on resonance
```

### Answer

No: the flip probability never exceeds $\Omega^2/(\Omega^2+\Delta^2)$.

## Limits

The rotating frame neglects a fast term: valid for weak drives near resonance.

## Exercises

1. A pulse of $\Omega t = \pi/2$ on $|0\rangle$, resonant?
2. Name of the $\Omega t = \pi$ pulse?

### Solutions

1. Equal superposition.
2. A $\pi$ pulse: a NOT gate up to phase.

## Summary

- Drive strength sets the speed; detuning limits the reach.
