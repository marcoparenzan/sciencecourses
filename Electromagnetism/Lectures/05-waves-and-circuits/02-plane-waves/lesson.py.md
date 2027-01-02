# 5.2 Plane waves: energy and polarisation

**Question.** How strong are the fields of sunlight, and what is polarisation?

**You need:** 4.5, 5.1. **You get:** the relations between E, B, intensity and polarisation.

## The idea

In a plane wave $\vec E$, $\vec B$ and the direction of travel $\hat k$ are mutually perpendicular, and

$$B = \frac Ec,\qquad\vec S = \frac{\vec E\times\vec B}{\mu_0},\qquad I = \langle S\rangle = \frac{\varepsilon_0cE_0^2}{2} \tag{1}$$

**Polarisation** is the path of the tip of $\vec E$ at a fixed point. With $E_y = a\cos\omega t$ and $E_z = b\cos(\omega t-\delta)$: a line if $\delta=0$, a circle if $\delta = 90°$ and $a=b$, otherwise an ellipse.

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

The tip of $\vec E$ seen looking along the direction of travel.

```python
wt = np.linspace(0, 2 * np.pi, 181)
plt.figure(figsize=(10, 3.6))
for k, (delta, name) in enumerate(((0, 'linear'), (45, 'elliptic'), (90, 'circular'))):
    plt.subplot(1, 3, k + 1)
    plt.plot(np.cos(wt), np.cos(wt - delta * np.pi / 180), color=BLUE, linewidth=2)
    frame(1.2)
    plt.title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Sunlight above the atmosphere: about 1361 W/m². Treated as one wave, the amplitudes, and the pressure $I/c$ on a black surface.

```python
I = 1361
E0 = np.sqrt(2 * I / (EPS0 * C0))
print(f'E0 = {E0:.0f} V/m, B0 = {E0 / C0 * 1e6:.2f} uT, pressure {I / C0 * 1e6:.2f} uPa')
```

```text
E0 = 1013 V/m, B0 = 3.38 uT, pressure 4.54 uPa
```

## Check

The average of $|\vec S|$ over a period equals (1), and the electric and magnetic energies are equal.

```python
phase = 2 * np.pi * np.arange(1000) / 1000
e = V(0, E0 * np.cos(phase))
b = V(0, 0, E0 / C0 * np.cos(phase))
mean = np.mean(np.cross(e, b)[:, 0]) / MU0
print(f'mean S = {mean:.1f} W/m2')
print(f'u_E = {EPS0 * E0 * E0 / 2 * 1e6:.3f} uJ/m3, u_B = {(E0 / C0) ** 2 / (2 * MU0) * 1e6:.3f} uJ/m3')
check(abs(mean - I) < 0.01, 'intensity')
```

```text
mean S = 1361.0 W/m2
u_E = 4.540 uJ/m3, u_B = 4.540 uJ/m3
```

### Answer

About 1 kV/m and 3.4 µT, with a pressure of a few micropascals: weak in force, large in power. Polarisation is how the direction of $\vec E$ moves in time; the intensity does not see it, a polariser does.

## Limits

Sunlight is not one wave: it is a mixture of frequencies and polarisations with random phases. The numbers are root mean equivalents.

## Exercises

1. How does $E_0$ change if the intensity falls to a quarter?
2. Why is the pressure on a mirror twice as large?

### Solutions

1. It halves.
2. The momentum of the wave is reversed, not just absorbed.

## Summary

- $\vec E\perp\vec B\perp\hat k$, $E=cB$.
- $I=\varepsilon_0cE_0^2/2$.
