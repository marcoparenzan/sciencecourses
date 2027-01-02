# 2.3 Gauss's law for electricity

**Question.** What is the flux of the electric field through a closed surface that surrounds charges?

**You need:** 1.3, 1.4, 2.1. **You get:** Gauss's law, checked on several surfaces.

## The idea

$$\oint_S \vec E\cdot d\vec A = \frac{q_{\text{inside}}}{\varepsilon_0}\qquad\Longleftrightarrow\qquad \nabla\cdot\vec E = \frac{\rho}{\varepsilon_0} \tag{1}$$

Only the charge **inside** counts: not where it is, not the shape of the surface. For one charge at the centre of a sphere it is Coulomb's law: $Kq/r^2 \times 4\pi r^2 = q/\varepsilon_0$. The area grows exactly as fast as the field falls, and that works only because the law is an **inverse square**.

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

A charge off centre, inside one circle and outside another.

```python
E = charge(1e-9, 0.3, 0.2)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(7, 6))
arrows(E, 3, 14)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
plt.plot(1.9 + 0.7 * np.cos(t), -1.4 + 0.7 * np.sin(t), color=GREEN, linewidth=2)
dot2(0.3, 0.2)
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The flux through three spheres. $q/\varepsilon_0$ for 1 nC:

```python
print(f'q / eps0        = {1e-9 / EPS0:.3f} V m')
print(f'radius 1        : {sphere_flux(E, V(0, 0), 1):.3f}')
print(f'radius 5        : {sphere_flux(E, V(0, 0), 5):.3f}')
print(f'not containing q: {abs(sphere_flux(E, V(3, 0), 1)):.3f}')
```

```text
q / eps0        = 112.941 V m
radius 1        : 112.922
radius 5        : 112.922
not containing q: 0.000
```

## Check

A cube instead of a sphere, face by face.

```python
a = 1
faces = [lambda u, v: V(a, u, v), lambda u, v: V(-a, v, u), lambda u, v: V(v, a, u),
         lambda u, v: V(u, -a, v), lambda u, v: V(u, v, a), lambda u, v: V(v, u, -a)]
cube = sum(flux(E, face, -a, a, -a, a) for face in faces)
print(f'cube of side 2  : {cube:.3f}')
check(abs(cube - 1e-9 / EPS0) < 0.05, 'flux through the cube')
```

```text
cube of side 2  : 112.944
```

### Answer

The flux is the enclosed charge divided by $\varepsilon_0$, for any closed surface. A charge outside contributes nothing: what enters also leaves. The local form says that charge is where field lines are born ($+$) and die ($-$).

## Limits

Gauss's law is always true, but it gives the **field** only when symmetry fixes its direction and makes it constant on the surface (2.4).

## Exercises

1. Flux through a sphere holding $+3$ nC and $-3$ nC?
2. A charge sits at the centre of a cube. Flux through one face?

### Solutions

1. Zero, although the field on the sphere is not zero.
2. $q/6\varepsilon_0$, by symmetry.

## Summary

- $\oint\vec E\cdot d\vec A = q_{\text{inside}}/\varepsilon_0$.
- Locally, $\nabla\cdot\vec E = \rho/\varepsilon_0$.
