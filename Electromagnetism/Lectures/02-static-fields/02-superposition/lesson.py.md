# 2.2 Superposition and the dipole

**Question.** How is the field of several charges found, and what does a pair $+q$, $-q$ look like from far away?

**You need:** 2.1. **You get:** superposition and the field of a dipole.

## The idea

The fields of several charges **add**:

$$\vec E(\vec r) = \sum_i K q_i\,\frac{\vec r-\vec r_i}{|\vec r-\vec r_i|^3} \tag{1}$$

This is **superposition**, an experimental fact that makes the equations linear. Two charges $\pm q$ at a distance $d$ are a **dipole**, of moment $p = qd$. Far away ($r \gg d$) their fields almost cancel:

$$E_{\text{axis}} \approx \frac{2Kp}{r^3},\qquad E_{\text{side}}\approx\frac{Kp}{r^3} \tag{2}$$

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

$+1$ nC at $x=-0.5$ m, $-1$ nC at $x=+0.5$ m.

```python
plus, minus = charge(1e-9, -0.5, 0), charge(-1e-9, 0.5, 0)

def E(p):
    return plus(p) + minus(p)

plt.figure(figsize=(6, 6))
arrows(E, 2, 12)
for k in range(12):
    field_line(E, -0.5 + 0.1 * np.cos((k + 0.5) * np.pi / 6), 0.1 * np.sin((k + 0.5) * np.pi / 6), 2)
dot2(-0.5, 0, ORANGE)
dot2(0.5, 0, BLUE)
frame(2)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The field far away, against the approximations (2). Here $p = 10^{-9}\cdot 1$ C m.

```python
moment = 1e-9
for r in (2, 10, 50):
    axis, side = norm(E(V(r, 0))), norm(E(V(0, r)))
    print(f'r = {r:2} m: axis {axis / (2 * K * moment / r ** 3):.4f}, side {side / (K * moment / r ** 3):.4f} of the approximation')
```

```text
r =  2 m: axis 1.1378, side 0.9131 of the approximation
r = 10 m: axis 1.0050, side 0.9963 of the approximation
r = 50 m: axis 1.0002, side 0.9999 of the approximation
```

## Check

Ten times further, the dipole field is a thousand times weaker.

```python
drop = norm(E(V(20, 0))) / norm(E(V(200, 0)))
print(f'ratio {drop:.1f}')
check(abs(drop - 1000) < 2, 'inverse cube')
```

```text
ratio 1001.2
```

### Answer

Add the fields of the single charges. A dipole seen from far away has a field that falls as $1/r^3$, twice as strong along its axis as to the side. Molecules such as water are dipoles: this is why neutral matter still interacts electrically.

## Limits

(2) is an approximation: at $r=2d$ it is off by more than ten per cent on the axis. Near the charges only the sum (1) is right.

## Exercises

1. Field at the midpoint of two equal charges $+q$?
2. In which direction does the dipole field point on the side axis?

### Solutions

1. Zero: the two fields cancel.
2. Opposite to the dipole moment (which points from $-q$ to $+q$).

## Summary

- Fields add.
- A dipole has $p=qd$ and a far field in $1/r^3$.
