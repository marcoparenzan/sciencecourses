# 23.1 Two experiments that ordinary probability does not explain

**Question.** Light passes a vertical polariser and is then blocked by a horizontal one. How can adding a third filter between them let light through?

**You need:** 9.5, 3.4. **You get:** why probabilities are not enough.

## The picture

A polariser projects onto its axis. Projections in different orders give different results.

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
def axis_of(degrees):
    return np.array([np.cos(np.radians(degrees)), np.sin(np.radians(degrees))])

def P(degrees):
    return np.outer(axis_of(degrees), axis_of(degrees))

light = axis_of(90)
two = P(0) @ light
mid = P(45) @ light
three = P(0) @ mid
plt.figure(figsize=(6, 6))
arrow(light, BLACK, label='after the first filter'); arrow(mid, BLUE, label='after the 45° filter'); arrow(three, ORANGE, label='after the last')
plt.axis('equal'); plt.xlim(-0.2, 1.2); plt.ylim(-0.2, 1.2); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The light field is a vector; a polariser keeps the part along its axis $a$:

$$E \mapsto (a a^\mathsf{T})E, \qquad \text{intensity} = |E|^2 \tag{1}$$

The same holds one photon at a time: then $|E|^2$ is the **probability** that the photon passes. The second experiment, two slits, says the same thing: close one slit and some dark places light up.

## Compute

```python
print(f'two filters:   intensity {num(two @ two, 3)}')
print(f'three filters: intensity {num(three @ three, 3)}')
wave1, wave2 = 1 + 0j, -1 + 0j
print(f'two slits at a dark point: |a+b|^2 = {num(abs(wave1 + wave2) ** 2)}, |a|^2 + |b|^2 = {num(abs(wave1) ** 2 + abs(wave2) ** 2)}')
```

```text
two filters:   intensity 0
three filters: intensity 0.25
two slits at a dark point: |a+b|^2 = 0, |a|^2 + |b|^2 = 2
```

## Check

```python
check(two @ two < 1e-20 and abs(three @ three - 0.25) < 1e-12, '0 and a quarter')
check(np.abs(P(0) @ P(45) - P(45) @ P(0)).max() > 0.1, 'order matters')
print('amplitudes add before squaring')
```

```text
amplitudes add before squaring
```

### Answer

Each filter projects onto its own axis: from $90^\circ$ to $45^\circ$ to $0^\circ$ something survives at each step, a quarter in all.

## Limits

Classical waves explain the intensities. What they do not explain is that single photons, one by one, build up the same figures.

## Exercises

1. With the middle filter at $30^\circ$?
2. With many filters, turning a little each time?

### Solutions

1. $\cos^2 60^\circ\cos^2 30^\circ = 3/16$.
2. Almost all the light arrives, rotated.

## Summary

- Add amplitudes first, square after: that allows cancellation.
