# 23.11 Superposition

**Question.** A qubit is in $(|0\rangle + |1\rangle)/\sqrt2$. Is it secretly $0$ or $1$, and we just do not know which?

**You need:** 1.3, 23.4, 23.10. **You get:** what a superposition is, and how to tell it from ignorance.

## The picture

The same measurement along an axis at every angle, on three preparations: two superpositions of $|0\rangle$ and $|1\rangle$, and a hidden coin that prepares $|0\rangle$ half of the time and $|1\rangle$ the other half.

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
```

```python
s = np.sqrt(0.5)
angle = np.linspace(0, 180, 181)
u0, u1 = np.cos(np.radians(angle)), np.sin(np.radians(angle))
plt.figure(figsize=(8, 4))
plt.plot(angle, (u0 * s + u1 * s) ** 2, color=BLUE, linewidth=2, label='|0> + |1>')
plt.plot(angle, (u0 * s - u1 * s) ** 2, color=ORANGE, linewidth=2, label='|0> - |1>')
plt.plot(angle, 0.5 * u0 ** 2 + 0.5 * u1 ** 2, '--', color=BLACK, label='coin: |0> or |1>')
plt.ylim(-0.05, 1.45)
plt.xlabel('angle of the measurement axis, degrees'); plt.ylabel('probability of the first outcome')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

At $0°$ the three agree: half. At $45°$ they are as different as they can be: certain, never, half.

## Equations

A **superposition** is a linear combination (1.3) of states, normalised:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle, \qquad |\alpha|^2 + |\beta|^2 = 1 \tag{1}$$

The probability of finding it along $u$ is

$$|\langle u|\psi\rangle|^2 = |\alpha|^2 |\langle u|0\rangle|^2 + |\beta|^2 |\langle u|1\rangle|^2 + 2\,\mathrm{Re}\!\left(\alpha\bar\beta\,\langle u|0\rangle \overline{\langle u|1\rangle}\right) \tag{2}$$

The first two terms are the coin. The third is **interference**: it depends on the relative phase of $\alpha$ and $\beta$, and it can add or cancel.

A gate is linear, so it acts on each part and the results add:

$$U(\alpha|0\rangle + \beta|1\rangle) = \alpha\, U|0\rangle + \beta\, U|1\rangle \tag{3}$$

## Compute

Apply the Hadamard matrix $H$ to $|0\rangle$, then apply it again. In the other experiment, look at the qubit between the two.

```python
H = s * np.array([[1, 1], [1, -1]])
zero, one = np.array([1, 0]), np.array([0, 1])
psi = H @ zero
twice = (H @ psi) ** 2
coin = 0.5 * (H @ zero) ** 2 + 0.5 * (H @ one) ** 2
print(f'after one H:        {show(psi ** 2, 2)}')
print(f'H, then H:          {show(twice, 2)}')
print(f'H, look, then H:    {show(coin, 2)}')
```

```text
after one H:        [0.5 0.5]
H, then H:          [1 0]
H, look, then H:    [0.5 0.5]
```

## Check

```python
check(abs(twice[0] - 1) < 1e-12 and twice[1] < 1e-12, 'the two ways to 1 cancel')
check(abs(coin[0] - 0.5) < 1e-12, 'a coin stays a coin')
print('a superposition is not a hidden coin')
```

```text
a superposition is not a hidden coin
```

### Answer

No. Both give $0$ and $1$ half of the time, but a second $H$ brings the superposition back to $|0\rangle$ every time, while the coin stays $50/50$. A superposition is one definite vector, not an unknown choice between two.

## Limits

"Superposition" says something about a vector **and** a basis: $(|0\rangle + |1\rangle)/\sqrt2$ is a superposition in the $0/1$ basis and a single basis vector, $|+\rangle$, in the $\pm$ basis. One measurement gives one outcome, so $\alpha$ and $\beta$ cannot be read from a single qubit.

## Exercises

1. Is $|0\rangle$ a superposition?
2. Apply $H$ to $(|0\rangle + i|1\rangle)/\sqrt2$. What is the probability of $0$?

### Solutions

1. In the $\pm$ basis, yes: $|0\rangle = (|+\rangle + |-\rangle)/\sqrt2$.
2. One half: the amplitude is $(1+i)/2$.

## Summary

- Superposition: a linear combination of states. It differs from ignorance by interference.
