# 2.7 Gauss's law for magnetism

**Question.** What is the flux of $\vec B$ through a closed surface?

**You need:** 2.3, 2.6. **You get:** the absence of magnetic charges, checked.

## The idea

$$\oint_S\vec B\cdot d\vec A = 0\qquad\Longleftrightarrow\qquad\nabla\cdot\vec B = 0 \tag{1}$$

for **every** closed surface. There is no magnetic charge: field lines of $\vec B$ do not start or end. Cutting a magnet gives two magnets, never a lonely north pole.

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

Side by side: the field of a charge, that leaves the circle, and of a current loop, that goes through it and back.

```python
E = charge(1e-9, 0, 0)
B = biot(lambda t: V(0, 0.5 * np.cos(t), 0.5 * np.sin(t)), 0, 2 * np.pi, 1)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
arrows(E, 2, 12)
plt.plot(1.2 * np.cos(t), 1.2 * np.sin(t), color=ORANGE, linewidth=2)
dot2(0, 0)
frame(2)
plt.title('E of a charge')
plt.subplot(1, 2, 2)
arrows(B, 2, 12)
plt.plot(1.2 * np.cos(t), 1.2 * np.sin(t), color=ORANGE, linewidth=2)
dot2(0, 0.5)
dot2(0, -0.5)
frame(2)
plt.title('B of a loop')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Through a sphere of radius 1.2 m, and through an **open** disc across the loop.

```python
closed = sphere_flux(B, V(0, 0), 1.2)
disc = flux(B, lambda u, v: V(0, u * np.cos(v), u * np.sin(v)), 0, 0.3, 0, 2 * np.pi, 60)
print(f'E through the sphere: {sphere_flux(E, V(0, 0), 1.2):.3f} V m')
print(f'B through the sphere: {abs(closed) * 1e9:.3f} nWb')
print(f'B through the disc  : {disc * 1e9:.3f} nWb')
```

```text
E through the sphere: 112.922 V m
B through the sphere: 0.000 nWb
B through the disc  : 417.794 nWb
```

## Check

The divergence is zero at every point away from the wire.

```python
for p in (V(0, 0), V(0.4, 0.2, 0.1), V(1.5, -1, 0.5)):
    check(abs(divergence(B, p)) < 1e-6, 'div B = 0')
print('div B = 0 at three points')
```

```text
div B = 0 at three points
```

### Answer

Zero, always. Every line of $\vec B$ that leaves a volume also enters it. An open surface can have a flux (that is what Faraday's law uses), a closed one cannot.

## Limits

No magnetic monopole has been observed. If one were, (1) would get a source term like (1) of 2.3.

## Exercises

1. The flux of $\vec B$ through one end of a closed cylinder is $\Phi$. What leaves through the rest?
2. Can $\vec B = (x, 0, 0)$ be a magnetic field?

### Solutions

1. $-\Phi$.
2. No: its divergence is 1.

## Summary

- $\nabla\cdot\vec B=0$: no magnetic charges.
- All closed surfaces have zero magnetic flux.
