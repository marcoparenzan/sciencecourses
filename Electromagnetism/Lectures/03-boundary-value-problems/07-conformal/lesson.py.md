# 3.7 Conjugate functions: the edge of a capacitor

**Question.** What does the field look like at the edge of two parallel plates, where the simple formula fails?

**You need:** 2.8, complex numbers. **You get:** a two-dimensional solution by a conformal map.

## The idea

The real and imaginary parts of an analytic function both satisfy Laplace's equation in two dimensions, and their level curves cross at right angles: one family can be equipotentials, the other field lines. The map

$$z=\frac{d}{2\pi}\left(1+w+e^w\right), \qquad w=u+iv,\quad -\pi\le v\le\pi \tag{1}$$

sends the strip $-\pi\le v\le\pi$ onto the whole plane cut along two half lines: the plates, at distance $d$. There $V=V_0\,v/2\pi$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.PlateEdge(u, v, gap)` returns the point $(x,y)$ of (1) for the coordinates $(u,v)$.

```python
import numpy as np
import matplotlib.pyplot as plt
import electromagnetics as em          # the equations: MathemaSharp.Electromagnetics

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'
C0, EPS0, MU0, QE, ME, MP, GRAV, K = em.Constants.All()

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def V(x, y, z=0.0):
    return np.array([x, y, z], dtype=float)

def norm(a):
    return np.sqrt(np.sum(a * a, axis=-1))

# Drawing. Arrows of the same length on a grid of the plane z = 0: the direction of the field.
def arrows(F, half, count=13, color=GRAY):
    step = 2 * half / (count - 1)
    points = np.array([[-half + i * step, -half + j * step, 0] for i in range(count) for j in range(count)])
    f = F(points)
    for p, v in zip(points, f):
        size = np.hypot(v[0], v[1])
        if not np.isfinite(size) or size == 0:
            continue
        a = 0.75 * step / size
        plt.quiver([p[0] - a * v[0] / 2], [p[1] - a * v[1] / 2], [a * v[0]], [a * v[1]], angles='xy', scale_units='xy', scale=1, color=color)

def field_line(F, x, y, half, color=BLUE, sense=1):
    xs, ys = em.FieldLines.Trace(F, x, y, half, sense * half / 150)
    plt.plot(xs, ys, color=color, linewidth=1.2)

def dot2(x, y, color=ORANGE):
    t = np.linspace(0, 2 * np.pi, 25)
    plt.fill(x + 0.07 * np.cos(t), y + 0.07 * np.sin(t), color=color)

def frame(half):
    plt.xlim(-half, half)
    plt.ylim(-half, half)
    plt.gca().set_aspect('equal')
```

## The picture

Lines of constant $v$ are equipotentials, lines of constant $u$ are field lines.

```python
plt.figure(figsize=(8, 6))
u = np.linspace(-5, 3, 161)
for v in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1):
    line = np.array([em.BoundaryValues.PlateEdge(s, v * np.pi, 1.0) for s in u])
    plt.plot(line[:, 0], line[:, 1], color=ORANGE if abs(v) == 1 else BLUE, linewidth=3 if abs(v) == 1 else 1.2)
for s in (-3, -2, -1, 0, 1, 2):
    line = np.array([em.BoundaryValues.PlateEdge(s, v, 1.0) for v in np.linspace(-np.pi, np.pi, 121)])
    plt.plot(line[:, 0], line[:, 1], color=GRAY, linewidth=1)
plt.xlim(-1, 1.5)
plt.ylim(-1.2, 1.2)
plt.gca().set_aspect('equal')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

Deep between the plates ($u\to-\infty$) the equipotentials are flat and evenly spaced: $y=(v/2\pi)d$.

```python
for v in (0.5, 1.5, 3.0):
    x, y = em.BoundaryValues.PlateEdge(-20.0, v, 1.0)
    print(f'v = {v:g}: y = {y:.6f}, v d / 2 pi = {v / (2 * np.pi):.6f}')
    check(abs(y - v / (2 * np.pi)) < 1e-6, 'uniform field inside')
print(f'end of the plate: x = {abs(em.BoundaryValues.PlateEdge(0.0, np.pi, 1.0)[0]):.3f}')
```

```text
v = 0.5: y = 0.079577, v d / 2 pi = 0.079577
v = 1.5: y = 0.238732, v d / 2 pi = 0.238732
v = 3: y = 0.477465, v d / 2 pi = 0.477465
end of the plate: x = 0.000
```

### Answer

The field bulges out beyond the plates and is very strong at the edge. The exact map adds a fringing capacitance to $\varepsilon_0A/d$.

## Limits

Only for two dimensions and infinitely thin plates, for which the field at the edge is infinite. Real designs round the edges or add guard rings.

## Exercises

1. Which map gives the field of a line charge?
2. Why do equipotentials and field lines cross at right angles?

### Solutions

1. The logarithm.
2. A conformal map keeps angles, and in the $w$ plane they are the lines $u$ and $v$.

## Summary

- An analytic function solves two-dimensional electrostatics.
- The map $1+w+e^w$ gives the edge of a plate capacitor.
