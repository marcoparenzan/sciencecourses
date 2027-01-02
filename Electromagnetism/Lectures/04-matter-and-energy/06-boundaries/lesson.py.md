# 4.6 At an interface: boundary conditions

**Question.** What happens to the fields where one material meets another?

**You need:** 1.4, 1.5, 2.3. **You get:** the four boundary conditions, checked with image charges.

## The idea

In materials use $\vec D = \varepsilon_0\varepsilon_r\vec E$ and $\vec H = \vec B/\mu_0\mu_r$. Apply the four laws to a flat box and a flat loop across the surface, with $\hat n$ from side 1 to side 2:

$$\hat n\cdot(\vec D_2-\vec D_1)=\rho_s,\quad\hat n\cdot(\vec B_2-\vec B_1)=0,\quad\hat n\times(\vec E_2-\vec E_1)=0,\quad\hat n\times(\vec H_2-\vec H_1)=\vec J_s \tag{1}$$

$\rho_s$ and $\vec J_s$ are the **free** surface charge and current. Between two insulators both are zero: tangential $E$ and normal $D$ are continuous, so field lines bend.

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

A charge in air above a material with $\varepsilon_r = 4$. The exact field uses **image charges**: above, the charge plus an image below; below, a weakened charge at the original place.

```python
e1, e2, q = 1, 4, 1e-9
source = charge(q, 0, 1)
image = charge(q * (e1 - e2) / (e1 + e2), 0, -1)
below = charge(2 * q / (e1 + e2), 0, 1)

def E(p):
    return source(p) + image(p) if p[1] >= 0 else below(p)

plt.figure(figsize=(7, 7))
for k in range(16):
    field_line(E, 0.08 * np.cos((k + 0.5) * np.pi / 8), 1 + 0.08 * np.sin((k + 0.5) * np.pi / 8), 3)
plt.plot([-3, 3], [0, 0], color=ORANGE, linewidth=2)
dot2(0, 1)
plt.text(-2.8, 0.15, 'eps 1')
plt.text(-2.8, -0.35, 'eps 4')
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Just above and just below three points of the surface.

```python
for x in (0.5, 1.0, 2.0):
    up = source(V(x, 0)) + image(V(x, 0))
    down = below(V(x, 0))
    print(f'x = {x:g}: Et {up[0]:.4f} | {down[0]:.4f}   eps En {e1 * up[1]:.4f} | {e2 * down[1]:.4f}')
```

```text
x = 0.5: Et 1.2862 | 1.2862   eps En -10.2895 | -10.2895
x = 1: Et 1.2710 | 1.2710   eps En -5.0841 | -5.0841
x = 2: Et 0.6431 | 0.6431   eps En -1.2862 | -1.2862
```

## Check

The refraction of the field lines: $\tan\theta_2/\tan\theta_1 = \varepsilon_2/\varepsilon_1$, angles from the normal.

```python
above = source(V(1, 0)) + image(V(1, 0))
inside = below(V(1, 0))
bend = (inside[0] / inside[1]) / (above[0] / above[1])
print(f'tan ratio {bend:.3f}, eps2 / eps1 = {e2 / e1:.3f}')
check(abs(bend - e2 / e1) < 1e-9, 'refraction of E')
```

```text
tan ratio 4.000, eps2 / eps1 = 4.000
```

### Answer

The tangential part of $\vec E$ and the normal part of $\vec D$ pass unchanged (with no free charge), so the normal part of $\vec E$ jumps and the lines bend away from the normal on the side of larger $\varepsilon$. The same conditions, applied to waves, give reflection and refraction (5.3).

## Limits

$\varepsilon_r$ is treated as a constant; real materials depend on frequency and sometimes on direction.

## Exercises

1. Field just inside a perfect conductor, and tangential field just outside?
2. $\vec B$ at the interface between two non magnetic materials without surface current?

### Solutions

1. Zero, and zero: $\vec E$ leaves a conductor at right angles.
2. Continuous, both components.

## Summary

- Normal $D$, normal $B$, tangential $E$ and $H$: continuous without free surface charge or current.
- Field lines refract.
