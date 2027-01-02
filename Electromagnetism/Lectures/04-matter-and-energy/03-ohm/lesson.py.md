# 4.3 Ohm's law at a point

**Question.** Why is the current in a metal proportional to the field, and not ever increasing?

**You need:** 4.1. **You get:** the conductivity from a model of collisions.

## The idea

$$\vec J = \sigma\vec E \tag{1}$$

A **property of materials**, not a law of the fields. The Drude model: electrons accelerate in the field, collide after a mean time $\tau$ and start again with a random velocity. The average velocity they gain is $\vec v_d = q\vec E\tau/m$, so

$$\sigma = \frac{nq^2\tau}{m} \tag{2}$$

with $n$ electrons per m³. For a wire of length $l$ and section $A$, (1) becomes $V = RI$ with $R = l/\sigma A$.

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

One electron, made-up units: it speeds up between collisions, and each collision resets it. Collision times are drawn from a fixed sequence, so both languages see the same ones.

```python
seed = 7
times, speeds = [0.0], [0.0]
now = 0.0
for i in range(25):
    seed = seed * 16807 % 2147483647
    free = -np.log(seed / 2147483647)
    now += free
    times += [now, now]
    speeds += [free, 0.0]
plt.figure(figsize=(9, 4.5))
plt.plot(times, speeds, color=BLUE, linewidth=1.5)
plt.plot([0, now], [1, 1], color=ORANGE, linewidth=2, linestyle='--', label='a tau')
plt.xlabel('time / tau')
plt.ylabel('velocity gained')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Looking at a random instant, the time since the last collision has mean $\tau$. Average over 100000 electrons, each with a thermal velocity a hundred times larger than the drift, which averages out.

```python
n = 100000
i = np.arange(n)
since = -np.log(1 - (i + 0.5) / n)          # time since the last collision, in tau
thermal = 2 * ((i * 0.6180339887498949) % 1) - 1
print(f'mean velocity {np.mean(thermal + 0.01 * since):.5f}, a tau = 0.01000')
```

```text
mean velocity 0.01000, a tau = 0.01000
```

## Check

Copper: $n = 8.5\times10^{28}$ m⁻³, $\sigma = 5.96\times10^7$ S/m. The collision time from (2), and the drift speed at 1 A in 1 mm².

```python
density, sigma, q, m = 8.5e28, 5.96e7, 1.602176634e-19, 9.1093837015e-31
tau = sigma * m / (density * q * q)
drift = 1.0 / 1e-6 / (density * q)
print(f'tau = {tau:.2E} s, drift {drift * 1000:.3f} mm/s, 1 m of wire: {1 / (sigma * 1e-6) * 1000:.2f} mohm')
check(2e-14 < tau < 3e-14, 'tau about 25 fs')
```

```text
tau = 2.49E-14 s, drift 0.073 mm/s, 1 m of wire: 16.78 mohm
```

### Answer

Collisions take away what the field gives: on average an electron keeps the acceleration of one free time, $a\tau$, so the current is proportional to the field. The drift is less than a tenth of a millimetre per second; the signal is fast because the **field** travels along the wire, not the electrons.

## Limits

The model gives the right form, not the right $\tau$ or its temperature dependence, which need quantum theory. Diodes, gases and superconductors do not obey (1).

## Exercises

1. Resistance of 10 m of copper, 2.5 mm²?
2. What happens to $\sigma$ if collisions become twice as frequent?

### Solutions

1. $10/(5.96\times10^7\cdot 2.5\times10^{-6}) \approx 67$ mΩ.
2. It halves.

## Summary

- $\vec J=\sigma\vec E$ is a material property.
- $\sigma = nq^2\tau/m$; drift speeds are tiny.
