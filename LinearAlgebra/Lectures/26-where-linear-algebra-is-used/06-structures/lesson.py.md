# 26.6 Mechanics and structures

**Question.** How far do three masses hanging on a chain of springs sag?

**You need:** 16.5, 16.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Displacements under load | stiffness matrix | solve, Cholesky (16.6) |
| Natural frequencies, resonance | stiffness and mass matrices | eigenvalues (16.9) |
| Stresses and principal directions | stress tensor | spectral theorem (16.2) |
| Finite elements | large sparse symmetric matrix | iterative solvers |
| Will it collapse? | null space of the stiffness | null space (7.2) |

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
```

```python
k, g = 100, 9.81
K = np.array([[2 * k, -k, 0], [-k, 2 * k, -k], [0, -k, k]])
u = np.linalg.solve(K, np.array([g, g, g]))
plt.figure(figsize=(6, 6))
for i in range(3):
    plt.plot([0, 1], [-(i + 1), -(i + 1) - u[i]], '--', color=GRAY)
    plt.plot([0], [-(i + 1)], 'o', color=GRAY, markersize=9)
    plt.plot([1], [-(i + 1) - u[i]], 'o', color=BLUE, markersize=9)
plt.text(-0.1, -0.4, 'no load'); plt.text(0.85, -0.4, 'loaded')
plt.xlim(-0.5, 1.5); plt.ylim(-4, 0)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Force balance at each mass:

$$K u = f, \qquad K = k\begin{bmatrix}2&-1&0\\-1&2&-1\\0&-1&1\end{bmatrix} \tag{1}$$

## Compute

```python
values = np.linalg.eigvalsh(K)[::-1]
print(f'displacements {show(u, 4)} m')
print(f'eigenvalues of K {show(values, 2)}')
```

```text
displacements [0.2943 0.4905 0.5886] m
eigenvalues of K [324.7 155.5 19.81]
```

## Check

```python
check(abs(u[0] - 3 * g / k) < 1e-9 and abs(u[1] - 5 * g / k) < 1e-9 and abs(u[2] - 6 * g / k) < 1e-9, '3, 5, 6 times g/k')
check(np.all(values > 0), 'stable: positive definite')
print('the structure holds')
```

```text
the structure holds
```

### Answer

0.294, 0.491 and 0.589 m: the top spring carries three masses, the bottom one only one.

## Limits

Linear only while the springs stay within Hooke's law and displacements are small.
