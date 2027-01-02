# 5.1 From the equations to waves

**Question.** Why do Maxwell's equations give waves, and how fast are they?

**You need:** 3.6. **You get:** the wave equation, and a simulation of it.

## The idea

For fields that depend only on $x$, with $\vec E = E_y\hat y$ and $\vec B = B_z\hat z$, the two curl equations read

$$\frac{\partial E_y}{\partial x} = -\frac{\partial B_z}{\partial t},\qquad\frac{\partial B_z}{\partial x} = -\mu_0\varepsilon_0\frac{\partial E_y}{\partial t} \tag{1}$$

Differentiate the first in $x$, use the second:

$$\frac{\partial^2E_y}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2E_y}{\partial t^2},\qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \tag{2}$$

Any shape $f(x-ct)$ solves it: it travels without changing. To simulate, (1) is stepped on two grids shifted by half a cell.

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

def charge(q, x0, y0, z0=0.0):
    """The field of a point charge q (coulomb)."""
    def E(p):
        dx, dy, dz = p[..., 0] - x0, p[..., 1] - y0, p[..., 2] - z0
        f = K * q / (dx * dx + dy * dy + dz * dz) ** 1.5
        return V(dx * f, dy * f, dz * f)
    return E

def biot(r, a, b, current, n=120):
    """The magnetic field of a current along the path r(t): the sum of the Biot-Savart pieces."""
    t = a + (b - a) / n * np.arange(n + 1)
    mid, dl = r((t[1:] + t[:-1]) / 2), r(t[1:]) - r(t[:-1])
    def B(p):
        dx, dy, dz = [p[..., k, None] - mid[:, k] for k in range(3)]
        w = MU0 * current / (4 * np.pi) / (dx * dx + dy * dy + dz * dz) ** 1.5
        return V(np.sum((dl[:, 1] * dz - dl[:, 2] * dy) * w, axis=-1),
                 np.sum((dl[:, 2] * dx - dl[:, 0] * dz) * w, axis=-1),
                 np.sum((dl[:, 0] * dy - dl[:, 1] * dx) * w, axis=-1))
    return B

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

A pulse moving right, at three moments. Units with $c=1$, cells of size 1, half a cell of time per step.

```python
def wave(eps, courant, steps, centre, width):
    """Ey and c Bz on two grids half a cell apart, stepped in turn (the Yee scheme). c = 1, dx = 1, dt = courant."""
    i = np.arange(len(eps))
    e = np.exp(-((i - centre) / width) ** 2)
    # the magnetic field half a step later and half a cell further: a pulse moving to the right
    h = np.exp(-((i + 0.5 - centre - courant / 2) / width) ** 2) * np.sqrt(eps)
    for s in range(steps):
        e[1:] -= courant / eps[1:] * (h[1:] - h[:-1])
        h[:-1] -= courant * (e[1:] - e[:-1])
    return e, h

vacuum = np.ones(400)
plt.figure(figsize=(9, 4))
for k, color in enumerate((BLUE, ORANGE, GREEN)):
    plt.plot(np.arange(400), wave(vacuum, 0.5, 200 * k, 60, 12)[0], color=color, linewidth=2, label=f'{200 * k} steps')
plt.xlabel('cell')
plt.ylabel('E')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The position of the peak gives the speed: cells travelled over time.

```python
start, end = np.argmax(wave(vacuum, 0.5, 0, 60, 12)[0]), np.argmax(wave(vacuum, 0.5, 400, 60, 12)[0])
print(f'peak from {start} to {end}: speed {(end - start) / (400 * 0.5):.3f} c')
```

```text
peak from 60 to 260: speed 1.000 c
```

## Check

The number behind $c$, in several types: $1/\sqrt{\mu_0\varepsilon_0}$.

```python
mu, eps = np.float32(MU0), np.float32(EPS0)
print(f'float32 c = {1 / np.sqrt(mu * eps):.0f} m/s')
print(f'float64 c = {1 / np.sqrt(MU0 * EPS0):.0f} m/s')
check(abs(1 / np.sqrt(MU0 * EPS0) - C0) < 1, 'speed of light')
```

```text
float32 c = 299792480 m/s
float64 c = 299792458 m/s
```

### Answer

A changing $\vec B$ makes a curling $\vec E$, a changing $\vec E$ a curling $\vec B$: the two feed each other and the disturbance moves on, at $1/\sqrt{\mu_0\varepsilon_0} = 299\,792\,458$ m/s. Light is this. The number has nine digits: a type that holds about seven, such as `float` or `Decimal32`, gets the last ones wrong.

## Limits

The grid is exact in one dimension only when $c\,dt = dx$; with $0.5$, as here, short wavelengths travel slightly slower than long ones (numerical dispersion).

## Exercises

1. What does $f(x+ct)$ describe?
2. What happens to the simulation if $c\,dt > dx$?

### Solutions

1. A wave moving towards $-x$.
2. It grows without bound: information cannot cross more than one cell per step.

## Summary

- The curl equations give the wave equation.
- $c=1/\sqrt{\mu_0\varepsilon_0}$.
