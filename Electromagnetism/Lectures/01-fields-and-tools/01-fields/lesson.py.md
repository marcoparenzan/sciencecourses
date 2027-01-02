# 1.1 A field: a value at every point

**Question.** The laws of electromagnetism speak of E and B. What kind of object are they, and how can one be drawn?

**You need:** vectors, functions of several variables. **You get:** two ways to draw a field.

## The idea

A **field** assigns a value to every point of space. Temperature is a scalar field; the wind is a **vector field**. Electromagnetism has two vector fields:

- $\vec E(\vec r, t)$, the **electric field**: the force on a unit charge at rest;
- $\vec B(\vec r, t)$, the **magnetic field**: what bends the path of a moving charge.

The whole theory says how charges and currents make these fields (Maxwell's equations, parts 2 and 3) and how the fields push charges (the Lorentz force, part 4).

A field is drawn with **arrows** (the direction at the points of a grid) or with **field lines** (curves that follow the field at every point):

$$\frac{d\vec r}{ds} = \frac{\vec F(\vec r)}{|\vec F(\vec r)|} \tag{1}$$

## The tools of the course

The first cell holds the few functions every lesson uses: vectors, sums along paths and over surfaces, and drawing.

```python
import numpy as np
import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'
EPS0, MU0, C0 = 8.8541878128e-12, 1.25663706212e-6, 299792458.0
K = 1 / (4 * np.pi * EPS0)

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def V(x, y, z=0.0):
    """One vector, or an array of vectors: the three components are on the last axis."""
    x, y, z = np.asarray(x, dtype=float), np.asarray(y, dtype=float), np.asarray(z, dtype=float)
    zero = x * 0 + y * 0 + z * 0
    return np.stack([x + zero, y + zero, z + zero], axis=-1)

def dot(a, b):
    return np.sum(a * b, axis=-1)

def norm(a):
    return np.sqrt(np.sum(a * a, axis=-1))

def line_integral(F, r, a, b, n=2000):
    """Sum of F . dl along the path r(t), a <= t <= b (midpoint rule)."""
    t = a + (b - a) / n * np.arange(n + 1)
    return np.sum(dot(F(r((t[1:] + t[:-1]) / 2)), r(t[1:]) - r(t[:-1])))

def flux(F, s, u0, u1, v0, v1, n=100):
    """Sum of F . n dA over the surface s(u, v); the normal is (ds/du) x (ds/dv)."""
    du, dv = (u1 - u0) / n, (v1 - v0) / n
    u = np.repeat(u0 + (np.arange(n) + 0.5) * du, n)
    v = np.tile(v0 + (np.arange(n) + 0.5) * dv, n)
    normal = np.cross(s(u + du / 2, v) - s(u - du / 2, v), s(u, v + dv / 2) - s(u, v - dv / 2))
    return np.sum(dot(F(s(u, v)), normal))

def sphere(c, radius):
    """u is the angle from the top, v the angle around; the normal points out."""
    return lambda u, v: c + V(radius * np.sin(u) * np.cos(v), radius * np.sin(u) * np.sin(v), radius * np.cos(u))

def sphere_flux(F, c, radius):
    return flux(F, sphere(c, radius), 0, np.pi, 0, 2 * np.pi)

def ring(x0, y0, radius, z0=0.0):
    """A circle in the plane z = z0, anticlockwise seen from above."""
    return lambda t: V(x0 + radius * np.cos(t), y0 + radius * np.sin(t), z0)

def divergence(F, p, h=1e-5):
    steps = np.eye(3) * h
    return sum((F(p + steps[i])[i] - F(p - steps[i])[i]) / (2 * h) for i in range(3))

def curl(F, p, h=1e-5):
    steps = np.eye(3) * h
    dx, dy, dz = [(F(p + steps[i]) - F(p - steps[i])) / (2 * h) for i in range(3)]
    return np.array([dy[2] - dz[1], dz[0] - dx[2], dx[1] - dy[0]])

def arrows(F, half, count=13, color=GRAY):
    """Arrows of the same length on a grid of the plane z = 0: the direction of the field."""
    step = 2 * half / (count - 1)
    for i in range(count):
        for j in range(count):
            x, y = -half + i * step, -half + j * step
            f = F(V(x, y))
            size = np.hypot(f[0], f[1])
            if not np.isfinite(size) or size == 0:
                continue
            a = 0.75 * step / size
            plt.quiver([x - a * f[0] / 2], [y - a * f[1] / 2], [a * f[0]], [a * f[1]], angles='xy', scale_units='xy', scale=1, color=color)

def field_line(F, x, y, half, color=BLUE, sense=1):
    """Small steps along the direction of the field (midpoint method)."""
    h = sense * half / 150
    xs, ys = [x], [y]
    for i in range(900):
        f = F(V(x, y))
        size = np.hypot(f[0], f[1])
        if not size > 0:
            break
        g = F(V(x + h / 2 * f[0] / size, y + h / 2 * f[1] / size))
        next_size = np.hypot(g[0], g[1])
        if not next_size > 0:
            break
        x, y = x + h * g[0] / next_size, y + h * g[1] / next_size
        if abs(x) > half or abs(y) > half:
            break
        xs.append(x)
        ys.append(y)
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
def F(p):
    return V(p[..., 0] - p[..., 1], p[..., 0] + p[..., 1])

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
