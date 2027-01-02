# 3.6 The four equations together

**Question.** Can one solution be checked against all four equations at once?

**You need:** 2.3, 2.7, 3.3, 3.5. **You get:** Maxwell's equations verified on a wave in empty space.

## The idea

In empty space ($\rho=0$, $\vec J=0$):

$$\nabla\cdot\vec E=0,\quad\nabla\cdot\vec B=0,\quad\nabla\times\vec E=-\frac{\partial\vec B}{\partial t},\quad\nabla\times\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

A candidate solution, a wave travelling along $x$:

$$\vec E = E_0\cos(kx-\omega t)\,\hat y,\qquad\vec B=\frac{E_0}{c}\cos(kx-\omega t)\,\hat z,\qquad\omega = ck \tag{2}$$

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

$E_y$ and $cB_z$ along $x$, at two times ($\lambda = 2\pi$ m).

```python
x = np.linspace(0, 4 * np.pi, 241)
plt.figure(figsize=(8, 4))
plt.plot(x, np.cos(x), color=BLUE, linewidth=2, label='t = 0')
plt.plot(x, np.cos(x - 1.2), color=ORANGE, linewidth=2, label='t = 4 ns')
plt.xlabel('x (m)')
plt.ylabel('E_y / E0 = c B_z / E0')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

At one point and time: the two divergences, and each curl beside its time derivative. $k = 1$ rad/m, $E_0 = 1$ V/m.

```python
def E(p, t):
    return V(0, np.cos(p[..., 0] - C0 * t), 0)

def B(p, t):
    return V(0, 0, np.cos(p[..., 0] - C0 * t) / C0)

at = V(0.7, 0.2, -0.4)
time, dt = 2e-9, 1e-5 / C0
curl_e = curl(lambda p: E(p, time), at)
curl_b = curl(lambda p: B(p, time), at)
dbdt = (B(at, time + dt) - B(at, time - dt)) / (2 * dt)
dedt = (E(at, time + dt) - E(at, time - dt)) / (2 * dt)
print(f'div E = {abs(divergence(lambda p: E(p, time), at)):.6f}, div B = {abs(divergence(lambda p: B(p, time), at)):.6f}')
print(f'(curl E)z = {curl_e[2]:.6f},  -dBz/dt = {-dbdt[2]:.6f}')
print(f'(curl B)y = {curl_b[1] * C0:.6f}/c,  mu0 eps0 dEy/dt = {MU0 * EPS0 * dedt[1] * C0:.6f}/c')
```

```text
div E = 0.000000, div B = 0.000000
(curl E)z = -0.100246,  -dBz/dt = -0.100246
(curl B)y = 0.100246/c,  mu0 eps0 dEy/dt = 0.100246/c
```

## Check

The speed in (2) is not free: $c = 1/\sqrt{\mu_0\varepsilon_0}$.

```python
print(f'1 / sqrt(mu0 eps0) = {1 / np.sqrt(MU0 * EPS0):.0f} m/s')
check(abs(curl_e[2] + dbdt[2]) < 1e-8 and abs(curl_b[1] - MU0 * EPS0 * dedt[1]) * C0 < 1e-6, 'Faraday and Ampere-Maxwell')
```

```text
1 / sqrt(mu0 eps0) = 299792458 m/s
```

### Answer

The wave (2) satisfies all four equations: both divergences are zero, and each curl equals its time derivative, provided the speed is $1/\sqrt{\mu_0\varepsilon_0}$. Measured constants of electricity and magnetism give the speed of light.

## Limits

One example verifies that it is a solution, not that the equations are right: that is what experiments do. A true plane wave fills all space, which no source makes.

## Exercises

1. What must change in (2) for the wave to travel towards $-x$?
2. Frequency of the wave with $k = 1$ rad/m?

### Solutions

1. $\cos(kx+\omega t)$ and $\vec B$ of opposite sign.
2. $f = ck/2\pi \approx 47.7$ MHz.

## Summary

- Four equations, two with sources, two with time derivatives.
- In empty space they support waves at speed $c$.
