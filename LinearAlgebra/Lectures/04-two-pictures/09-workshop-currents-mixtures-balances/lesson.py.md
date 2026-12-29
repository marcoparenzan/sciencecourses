# 4.9 Workshop: currents, mixtures and balances

**Question.** Three problems from three trades: two loops of a circuit, a mixture of acids, a weight on two ropes. What do they share?

**You need:** 4.6. **You get:** practice in writing $Ax = b$.

## The picture

A weight of 100 N hangs from two ropes, pulling at $150°$ and at $60°$. The three forces must add to zero:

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
def arrow(v, color=BLUE, label=None, start=(0, 0), width=2):
    """An arrow in the plane from start to start + v."""
    plt.quiver(start[0], start[1], v[0], v[1], angles='xy', scale_units='xy', scale=1, color=color, label=label, linewidth=width)
```

```python
u1 = np.array([np.cos(np.radians(150)), np.sin(np.radians(150))])
u2 = np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
up = np.array([0, 100])
T = np.linalg.solve(np.column_stack([u1, u2]), up)

plt.figure()
arrow(T[0] * u1, BLUE, label='rope 1')
arrow(T[1] * u2, ORANGE, label='rope 2')
arrow((0, -100), BLACK, label='weight')
plt.axis('equal'); plt.grid(True); plt.xlim(-110, 110); plt.ylim(-110, 90); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

**Ropes.** $T_1 u_1 + T_2 u_2 = (0, 100)$.

**Circuit.** Two loops share a resistor of $6\,\Omega$; the first also has $2\,\Omega$ and a 12 V source, the second $4\,\Omega$. Kirchhoff's voltage law around each loop:

$$\begin{bmatrix}8 & -6\\-6 & 10\end{bmatrix}\begin{bmatrix}i_1\\i_2\end{bmatrix} = \begin{bmatrix}12\\0\end{bmatrix} \tag{1}$$

**Mixture.** Make 6 litres at 20% from acids at 10% and 40%:

$$\begin{bmatrix}1&1\\0.1&0.4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix}6\\1.2\end{bmatrix} \tag{2}$$

## Compute

```python
current = np.linalg.solve([[8, -6], [-6, 10]], [12, 0])
litres = np.linalg.solve([[1, 1], [0.1, 0.4]], [6, 1.2])
print('tensions (N):  ' + show(T, 2))
print('currents (A):  ' + show(current, 4))
print('litres:        ' + show(litres, 2))
```

```text
tensions (N):  [50 86.6]
currents (A):  [2.7273 1.6364]
litres:        [4 2]
```

## Check

Each answer against a physical balance:

```python
source = 12 * current[0]
heat = 2 * current[0]**2 + 4 * current[1]**2 + 6 * (current[0] - current[1])**2
print(f'power given {num(source)} W, turned into heat {num(heat)} W')
check(abs(source - heat) < 1e-9, 'energy')
check(abs(T[0] - 50) < 1e-9 and abs(T[1] - 50 * np.sqrt(3)) < 1e-9, 'tensions')
check(abs(0.1 * litres[0] + 0.4 * litres[1] - 0.2 * 6) < 1e-12, 'acid')
```

```text
power given 32.7273 W, turned into heat 32.7273 W
```

### Answer

They are the same problem: two unknowns that add, each in its own proportion, to a known total.

## Limits

Linearity is an assumption of each model: ideal resistors, volumes that add, ropes that do not stretch.

## Exercises

1. Make 10 litres at 30% from the same acids.
2. Why is the matrix of the circuit symmetric?

### Solutions

1. $x + y = 10$, $0.1x + 0.4y = 3$: $y = 20/3$, $x = 10/3$.
2. The shared resistor couples loop 1 to 2 exactly as 2 to 1.

## Summary

- Name the unknowns, write one balance for each, read off $A$ and $b$.
- Check the result against a law that was not used.
