# 11.8 Change of variables: the Jacobian

**Question.** Why does the area element in polar coordinates contain an $r$?

**You need:** 11.1, the derivative. **You get:** determinants in calculus.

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
plt.figure(figsize=(10, 4.5))
plt.subplot(1, 2, 1)
for i in range(5):
    plt.plot([i * 0.5, i * 0.5], [0, np.pi / 2], color=GRAY, linewidth=1)
for k in range(7):
    plt.plot([0, 2], [k * np.pi / 12, k * np.pi / 12], color=GRAY, linewidth=1)
plt.title('grid in (r, theta)'); plt.xlabel('r'); plt.ylabel('theta')
plt.subplot(1, 2, 2)
th = np.linspace(0, np.pi / 2, 60)
for i in range(1, 5):
    plt.plot(i * 0.5 * np.cos(th), i * 0.5 * np.sin(th), color=GRAY, linewidth=1)
for k in range(7):
    plt.plot([0, 2 * np.cos(k * np.pi / 12)], [0, 2 * np.sin(k * np.pi / 12)], color=GRAY, linewidth=1)
plt.axis('equal'); plt.title('its image')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

Equal rectangles become cells that grow with the distance from the origin.

## Equations

Near a point a smooth map is almost linear: its matrix is the **Jacobian** $J$ of partial derivatives, and areas scale by $\lvert\det J\rvert$. For $x = r\cos\theta$, $y = r\sin\theta$:

$$J = \begin{bmatrix}\cos\theta & -r\sin\theta\\\sin\theta & r\cos\theta\end{bmatrix}, \qquad \det J = r \tag{1}$$

so $dx\,dy = r\,dr\,d\theta$.

## Compute

```python
def J(r, t):
    return np.array([[np.cos(t), -r * np.sin(t)], [np.sin(t), r * np.cos(t)]])

for r in (0.5, 1, 2):
    print(f'r = {num(r)}: det J = {num(np.linalg.det(J(r, 0.7)))}')
n = 200
r = (np.arange(n) + 0.5) * 2.0 / n
t = (np.arange(n) + 0.5) * 2 * np.pi / n
R, T = np.meshgrid(r, t)
dets = np.cos(T) * (R * np.cos(T)) - (-R * np.sin(T)) * np.sin(T)     # the determinant of J at every cell
area = dets.sum() * (2.0 / n) * (2 * np.pi / n)
print(f'disc of radius 2: {num(area)}')
```

```text
r = 0.5: det J = 0.5
r = 1: det J = 1
r = 2: det J = 2
disc of radius 2: 12.5664
```

## Check

```python
check(abs(np.linalg.det(J(2, 0.7)) - 2) < 1e-12, 'det = r')
check(abs(area - 4 * np.pi) < 1e-6, '4 pi')
print(f'4 pi = {num(4 * np.pi)}')
```

```text
4 pi = 12.5664
```

### Answer

Because $\det J = r$: a small rectangle $dr \times d\theta$ becomes a cell of sides $dr$ and $r\,d\theta$.

## Limits

At $r = 0$ the determinant vanishes and the coordinates are not one to one.

## Exercises

1. What is the Jacobian determinant of a linear map?
2. Of $(u,v) \mapsto (2u, 3v)$?

### Solutions

1. The determinant of its matrix, everywhere.
2. 6.

## Summary

- Locally every smooth map is a matrix.
- Its determinant is the local area factor.
