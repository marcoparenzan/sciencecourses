# 2.4 Gauss at work: sphere, line, plane

**Question.** When does Gauss's law give the field directly, without adding over the charges?

**You need:** 2.3. **You get:** the fields of three symmetric charges, checked by direct sums.

## The idea

With enough symmetry, choose a surface on which $E$ is constant:

| Charge | Surface | Field |
|---|---|---|
| Ball of charge $Q$, radius $R$ | sphere | $KQr/R^3$ inside, $KQ/r^2$ outside |
| Line, $\lambda$ C/m | cylinder | $\lambda/2\pi\varepsilon_0 r$ |
| Plane, $\sigma$ C/m² | flat box | $\sigma/2\varepsilon_0$ |

One, two, three directions of symmetry: the field falls as $1/r^2$, $1/r$, or not at all.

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

The three laws, all equal to 1 at $r=1$.

```python
r = np.linspace(0.05, 3, 120)
plt.figure(figsize=(8, 4.5))
plt.plot(r, np.where(r < 1, r, 1 / r ** 2), color=BLUE, linewidth=2, label='ball')
plt.plot(r, 1 / r, color=ORANGE, linewidth=2, label='line')
plt.plot(r, np.ones(len(r)), color=GREEN, linewidth=2, label='plane')
plt.xlabel('distance')
plt.ylim(0, 4)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A **line** of length $2L$, $\lambda = 1$ nC/m, at $r=0.5$ m: add the pieces and let $L$ grow.

```python
lam, at = 1e-9, 0.5

def line(half, n=100000):
    h = 2 * half / n
    z = -half + (np.arange(n) + 0.5) * h
    return np.sum(K * lam * h * at / (at ** 2 + z ** 2) ** 1.5)

for half in (0.5, 5, 50):
    print(f'L = {half:3g} m: E = {line(half):.3f} V/m')
print(f'Gauss, infinite line: {lam / (2 * np.pi * EPS0 * at):.3f} V/m')
```

```text
L = 0.5 m: E = 25.421 V/m
L =   5 m: E = 35.772 V/m
L =  50 m: E = 35.948 V/m
Gauss, infinite line: 35.950 V/m
```

## Check

A **disc** of radius $R$, $\sigma = 1$ nC/m², at 0.1 m from its centre: add the rings.

```python
sigma, z0 = 1e-9, 0.1

def disc(radius, n=100000):
    h = radius / n
    s = (np.arange(n) + 0.5) * h
    return np.sum(K * sigma * 2 * np.pi * s * h * z0 / (s ** 2 + z0 ** 2) ** 1.5)

for radius in (0.1, 1, 10):
    print(f'R = {radius:3g} m: E = {disc(radius):.3f} V/m')
print(f'Gauss, infinite plane: {sigma / (2 * EPS0):.3f} V/m')
check(abs(disc(10) / (sigma / (2 * EPS0)) - 1) < 0.02, 'a wide disc is a plane')
```

```text
R = 0.1 m: E = 16.540 V/m
R =   1 m: E = 50.851 V/m
R =  10 m: E = 55.906 V/m
Gauss, infinite plane: 56.470 V/m
```

### Answer

For a ball, a long line and a wide plane, symmetry says where the field points and where it is constant, so the flux is just field times area. The direct sums approach the same values as the line and the disc grow.

## Limits

Infinite lines and planes do not exist. The formulas hold near the middle, at distances small compared with the size.

## Exercises

1. Field between two parallel planes with $+\sigma$ and $-\sigma$?
2. Field inside a hollow charged sphere?

### Solutions

1. $\sigma/\varepsilon_0$ between them, zero outside: the parallel plate capacitor.
2. Zero: no charge inside the Gaussian sphere.

## Summary

- Sphere $1/r^2$, line $1/r$, plane constant.
- Gauss gives the field only with symmetry.
