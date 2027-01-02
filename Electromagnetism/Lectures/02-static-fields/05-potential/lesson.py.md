# 2.5 Potential and equipotentials

**Question.** The electrostatic field has no circulation. What follows?

**You need:** 1.2, 2.2. **You get:** the potential, its level lines and the link with voltage.

## The idea

For charges at rest $\oint\vec E\cdot d\vec l = 0$, so there is a scalar **potential** $V$ with

$$\vec E = -\nabla V,\qquad V_a - V_b = \int_a^b \vec E\cdot d\vec l \tag{1}$$

For a point charge $V = Kq/r$, and potentials of several charges add as numbers. The difference $V_a - V_b$ is the **voltage** of circuit theory. Level lines of $V$ (equipotentials) cross the field lines at right angles.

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

The equipotentials of the dipole of 2.2, with its field lines.

```python
plus, minus = charge(1e-9, -0.5, 0), charge(-1e-9, 0.5, 0)

def E(p):
    return plus(p) + minus(p)

def potential(p):
    return K * 1e-9 / norm(p - V(-0.5, 0)) - K * 1e-9 / norm(p - V(0.5, 0))

grid = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(grid, grid)
plt.figure(figsize=(6, 6))
plt.contour(X, Y, potential(V(X, Y)), [-16, -8, -4, -2, 2, 4, 8, 16], colors=ORANGE)
for k in range(8):
    field_line(E, -0.5 + 0.1 * np.cos((k + 0.5) * np.pi / 4), 0.1 * np.sin((k + 0.5) * np.pi / 4), 2)
frame(2)
plt.title('equipotentials (orange) and field lines (blue)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The voltage between two points, from $V$ and from two different paths of $\vec E$.

```python
a, b = V(-1, 0.5), V(1, 1)

def direct(t):
    return a + t[:, None] * (b - a)

def detour(t):
    return direct(t) + V(0, np.sin(np.pi * t))

print(f'V(a) - V(b)  = {potential(a) - potential(b):.4f} V')
print(f'direct path  = {line_integral(E, direct, 0, 1):.4f} V')
print(f'curved path  = {line_integral(E, detour, 0, 1):.4f} V')
```

```text
V(a) - V(b)  = 10.0794 V
direct path  = 10.0794 V
curved path  = 10.0794 V
```

## Check

The field is minus the slope of the potential.

```python
p = V(0.2, 0.7)
h = 1e-5
gx = (potential(p + V(h, 0)) - potential(p - V(h, 0))) / (2 * h)
gy = (potential(p + V(0, h)) - potential(p - V(0, h))) / (2 * h)
print(f'E       = ({E(p)[0]:.3f}, {E(p)[1]:.3f})')
print(f'-grad V = ({-gx:.3f}, {-gy:.3f})')
check(norm(E(p) + V(gx, gy)) < 1e-5, 'E = -grad V')
```

```text
E       = (12.589, -7.758)
-grad V = (12.589, -7.758)
```

### Answer

No circulation means the work between two points does not depend on the path, so one number per point, the potential, holds the whole field. Its differences are voltages; Kirchhoff's voltage law is the statement that the circulation is zero.

## Limits

With a changing magnetic field the circulation of $\vec E$ is **not** zero (3.3): then "the voltage between two points" depends on the path.

## Exercises

1. Potential on the plane half way between the two charges of a dipole?
2. Why do field lines cross equipotentials at right angles?

### Solutions

1. Zero.
2. Moving along a level line does not change $V$, so $\vec E$ has no component along it.

## Summary

- $\vec E = -\nabla V$ for static charges.
- Voltage is a difference of potential.
