# 4.2 Crossed fields: drift and velocity selector

**Question.** A charge in an electric and a magnetic field at right angles goes sideways. Why?

**You need:** 4.1. **You get:** the E×B drift and the velocity selector.

## The idea

With uniform $\vec E\perp\vec B$, there is a velocity at which the two forces cancel:

$$\vec v_d = \frac{\vec E\times\vec B}{B^2},\qquad |v_d| = E/B \tag{1}$$

Any motion is that **drift** plus a circle. The drift is the same for all charges, of either sign and any mass. A charge entering with exactly $v = E/B$ goes straight: a **velocity selector**.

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

Units with $q/m=1$: $E = 0.5$ upwards, $B = 1$ out of the page. Three initial speeds.

```python
def path(v0, turns=3, per_turn=200):
    h = 2 * np.pi / per_turn
    e, b = np.array([0, 0.5, 0]), np.array([0.0, 0, 1])
    r, v = np.array([0.0, 0, 0]), np.array([v0, 0.0, 0])
    t = h / 2 * b
    s = 2 / (1 + dot(t, t)) * t
    xs, ys = [0.0], [0.0]
    for i in range(turns * per_turn):
        minus = v + h / 2 * e
        plus = minus + np.cross(minus + np.cross(minus, t), s)
        v = plus + h / 2 * e
        r = r + h * v
        xs.append(r[0])
        ys.append(r[1])
    return np.array(xs), np.array(ys)

plt.figure(figsize=(10, 4))
for v0, color in ((0.0, BLUE), (0.5, GREEN), (1.0, ORANGE)):
    xs, ys = path(v0)
    plt.plot(xs, ys, color=color, linewidth=2, label=f'v0 = {v0:g}')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The mean velocity along $x$ over three turns, against $E/B = 0.5$.

```python
for v0 in (0.0, 0.5, 1.0):
    xs, ys = path(v0)
    print(f'v0 = {v0:g}: mean drift {xs[-1] / (3 * 2 * np.pi):.3f}, height {max(abs(ys.max()), abs(ys.min())):.3f}')
```

```text
v0 = 0: mean drift 0.500, height 1.000
v0 = 0.5: mean drift 0.500, height 0.000
v0 = 1: mean drift 0.500, height 1.000
```

## Check

A selector with $E = 10^5$ V/m and $B = 0.1$ T passes $10^6$ m/s: there the force is zero.

```python
force = V(0, 1e5) + np.cross(V(1e6, 0), V(0, 0, 0.1))
print(f'force per coulomb at E/B: {norm(force):.3f} V/m')
drift = np.cross(V(0, 1e5), V(0, 0, 0.1)) / 0.01
print(f'E x B / B^2 = ({drift[0]:.0f}, {drift[1]:.0f}) m/s')
check(norm(force) < 1e-9 and abs(drift[0] - 1e6) < 1e-6, 'selector')
```

```text
force per coulomb at E/B: 0.000 V/m
E x B / B^2 = (1000000, 0) m/s
```

### Answer

Where the electric field speeds the charge up, its circle gets wider, where it slows it down, narrower: the circle does not close and moves sideways, at $E/B$. The same drift for ions and electrons moves whole plasmas.

## Limits

With $E > cB$ the drift would exceed the speed of light: then there is no drift frame and the charge keeps accelerating.

## Exercises

1. Does a negative charge drift the other way?
2. Speed selected by 300 V/m and 1 mT?

### Solutions

1. No: $q$ does not appear in (1).
2. $3\times10^5$ m/s.

## Summary

- Drift $\vec E\times\vec B/B^2$, independent of charge and mass.
- Straight path only at $v=E/B$.
