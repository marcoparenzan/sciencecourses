# 4.5 Poynting's theorem: where energy flows

**Question.** A resistor heats up. By which road does the energy arrive?

**You need:** 1.3, 4.3, 4.4. **You get:** the Poynting vector and the energy balance.

## The idea

From Maxwell's equations follows a conservation law for energy:

$$\frac{d}{dt}\int_V u\,dV + \oint_{\partial V}\vec S\cdot d\vec A = -\int_V\vec J\cdot\vec E\,dV,\qquad\vec S=\frac{\vec E\times\vec B}{\mu_0} \tag{1}$$

$\vec S$, the **Poynting vector**, is the power crossing a unit area. $\vec J\cdot\vec E$ is the power the fields give to the charges.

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

A resistive wire of radius 1 mm, seen end on. $E$ runs along the wire, towards you; $B$ circles it. $\vec S$ points **inwards**.

```python
a, length, current, volts = 1e-3, 1, 2, 3

def E(p):
    return V(0, 0, np.full(p.shape[:-1], volts / length))

def B(p):
    r2 = p[..., 0] ** 2 + p[..., 1] ** 2
    f = MU0 * current / (2 * np.pi * np.maximum(r2, a * a))
    return V(-p[..., 1] * f, p[..., 0] * f)

def S(p):
    return np.cross(E(p), B(p)) / MU0

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(lambda p: S(0.001 * p), 3, 12, ORANGE)
plt.plot(np.cos(t), np.sin(t), color=BLUE, linewidth=2)
frame(3)
plt.xlabel('mm')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The flux of $\vec S$ through the side of the wire, outward positive.

```python
through = flux(S, lambda u, v: V(a * np.cos(u), a * np.sin(u), v), 0, 2 * np.pi, 0, length)
print(f'power through the surface {through:.3f} W, V I = {volts * current:.3f} W')
```

```text
power through the surface -5.999 W, V I = 6.000 W
```

## Check

Steady state, so the stored energy is constant and (1) says: inflow equals the Joule heat $\int\vec J\cdot\vec E\,dV$.

```python
joule = current / (np.pi * a * a) * (volts / length) * np.pi * a * a * length
print(f'Joule heat {joule:.3f} W')
check(abs(-through - joule) < 0.01, 'Poynting')
```

```text
Joule heat 6.000 W
```

### Answer

It enters **from the side**, through the space around the wire: the flux of $\vec E\times\vec B/\mu_0$ into the surface is exactly $VI$. The source fills the space with fields, the wires guide them, and the energy flows where both fields are.

## Limits

Only the flux through a closed surface has an undisputed meaning; $\vec S$ at a point is the usual, not the only possible, choice.

## Exercises

1. Where does the energy flow in a coaxial cable?
2. $\vec S$ for $E$ and $B$ parallel?

### Solutions

1. In the insulator between the conductors, along the cable.
2. Zero.

## Summary

- $\vec S=\vec E\times\vec B/\mu_0$ is the power per unit area.
- Circuit power $VI$ travels in the fields.
