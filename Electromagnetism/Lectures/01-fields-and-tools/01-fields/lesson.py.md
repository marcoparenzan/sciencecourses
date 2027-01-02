# 1.1 A field: a value at every point

**Question.** The laws of electromagnetism speak of E and B. What kind of object are they, and how can one be drawn?

**You need:** vectors, functions of several variables. **You get:** two ways to draw a field.

## The idea

A **field** assigns a value to every point of space. Temperature is a scalar field; the wind is a **vector field**. Electromagnetism has two vector fields:

- $\vec E(\vec r, t)$, the **electric field**: the force on a unit charge at rest;
- $\vec B(\vec r, t)$, the **magnetic field**: what bends the path of a moving charge.

The whole theory says how charges and currents make these fields (Maxwell's equations, parts 2 to 7) and how the fields push charges (the Lorentz force, 7.4).

A field is drawn with **arrows** (the direction at the points of a grid) or with **field lines** (curves that follow the field at every point):

$$\frac{d\vec r}{ds} = \frac{\vec F(\vec r)}{|\vec F(\vec r)|} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Vector3<T>` (from `MathemaSharp.Geometry`) is the vector; `Fields.Linear(r1, r2, r3)` is the field $\vec F = M\vec r$; `FieldLines.Trace` integrates equation (1).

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

A made-up plane field with a swirl and an outflow, $\vec F = (x - y,\; x + y)$.

```python
F = em.Fields.Linear((1, -1, 0), (1, 1, 0), (0, 0, 0))
plt.figure(figsize=(6, 6))
arrows(F, 2)
for k in range(6):
    field_line(F, 0.15 * np.cos(k * np.pi / 3), 0.15 * np.sin(k * np.pi / 3), 2)
frame(2)
plt.title('arrows and six field lines')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The arrows of the picture all have the same length: the **strength** is lost. It is a separate number at each point.

```python
for x, y in ((0, 0), (1, 0), (1, 1), (2, 2)):
    f = F(V(x, y))
    print(f'at ({x}, {y}): F = ({f[0]:g}, {f[1]:g}), strength {norm(f):.3f}')
```

```text
at (0, 0): F = (0, 0), strength 0.000
at (1, 0): F = (1, 1), strength 1.414
at (1, 1): F = (0, 2), strength 2.000
at (2, 2): F = (0, 4), strength 4.000
```

## Check

The same vector type works with binary and decimal numbers: it is written once, with **generic math**. The length of $(1,1)$ is $\sqrt2$.

```python
for kind in (np.float32, np.float64):
    v = np.array([1, 1, 0], dtype=kind)
    print(f'{v.dtype}: {np.sqrt(np.sum(v * v))}')
check(abs(norm(V(1, 1)) - np.sqrt(2)) < 1e-15, 'length of (1, 1)')
```

```text
float32: 1.4142135381698608
float64: 1.4142135623730951
```

### Answer

$\vec E$ and $\vec B$ are vector fields: three numbers at every point and instant. Arrows show the direction on a grid, field lines show how the directions join up. Neither shows everything: in this picture the strength grows with the distance from the centre, and only the table says so.

## Limits

A field line picture depends on where the lines are started. Dense lines mean a strong field only when the lines are chosen with that rule, as for point charges in three dimensions (2.2). The plane drawings of this course are **slices** of a field in space.

## Exercises

1. Where is $\vec F = (x - y, x + y)$ zero?
2. What are the field lines of $\vec F = (x, y)$?

### Solutions

1. $x = y$ and $x = -y$ together: only at the origin.
2. The half lines leaving the origin.

## Summary

- A field is a function of position; $\vec E$ and $\vec B$ are vector fields.
- Arrows give the direction at points, field lines follow it.
- In C# the vector is `V3<T>`, for any IEEE type.
