# 3.1 Charge is conserved: the continuity equation

**Question.** Charge is neither created nor destroyed. How is that written for each point of space?

**You need:** 1.4. **You get:** the continuity equation and Kirchhoff's current law as its special case.

## The idea

$\rho$ is the charge per unit volume, $\vec J$ the current per unit area. The charge inside a volume changes only by what flows through its surface:

$$\frac{d}{dt}\int_V\rho\,dV = -\oint_{\partial V}\vec J\cdot d\vec A\qquad\Longleftrightarrow\qquad\frac{\partial\rho}{\partial t}+\nabla\cdot\vec J=0 \tag{1}$$

This is **local** conservation: charge cannot vanish here and appear far away, it must travel. At a node of a circuit, where no charge piles up, (1) says that the currents sum to zero: Kirchhoff's current law.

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

A made-up cloud of charge on a line, moving to the right at 1 m/s and spreading: $\rho$ at three times.

```python
def rho(x, t):
    w = 0.5 + 0.2 * t
    return np.exp(-((x - t) / w) ** 2) / (w * np.sqrt(np.pi))

def J(x, t):
    return rho(x, t) * (1 + 0.2 * (x - t) / (0.5 + 0.2 * t))

x = np.linspace(-2, 6, 321)
plt.figure(figsize=(8, 4))
for k, color in enumerate((BLUE, ORANGE, GREEN)):
    plt.plot(x, rho(x, 1.5 * k), color=color, linewidth=2, label=f't = {1.5 * k:g} s')
plt.xlabel('x (m)')
plt.ylabel('charge per metre')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The total charge stays 1 C.

```python
def charge_between(a, b, t, n=4000):
    h = (b - a) / n
    return np.sum(rho(a + (np.arange(n) + 0.5) * h, t)) * h

for t in (0, 1.5, 3):
    print(f't = {t:g} s: total {charge_between(-20, 30, t):.6f} C')
```

```text
t = 0 s: total 1.000000 C
t = 1.5 s: total 1.000000 C
t = 3 s: total 1.000000 C
```

## Check

Between $x=0$ and $x=2$: the rate of change of the charge equals what enters at 0 minus what leaves at 2. And (1) holds at a point.

```python
t0, h = 1, 1e-4
rate = (charge_between(0, 2, t0 + h) - charge_between(0, 2, t0 - h)) / (2 * h)
net = J(0, t0) - J(2, t0)
local = (rho(1.3, t0 + h) - rho(1.3, t0 - h)) / (2 * h) + (J(1.3 + h, t0) - J(1.3 - h, t0)) / (2 * h)
print(f'rate of change {rate:.5f}, in minus out {net:.5f}')
print(f'drho/dt + dJ/dx at x = 1.3: {abs(local):.5f}')
check(abs(rate - net) < 1e-5 and abs(local) < 1e-5, 'continuity')
```

```text
rate of change -0.05984, in minus out -0.05984
drho/dt + dJ/dx at x = 1.3: 0.00000
```

### Answer

$\partial_t\rho + \nabla\cdot\vec J = 0$: where current flows out of a point, the charge there falls. It is not one of Maxwell's four equations, because it follows from them (3.5).

## Limits

$\rho$ and $\vec J$ are averages over many carriers. At the scale of single electrons they are sums of points.

## Exercises

1. Three wires meet at a node: 2 A and 3 A come in. What leaves by the third?
2. A steady current flows. What is $\nabla\cdot\vec J$?

### Solutions

1. 5 A.
2. Zero, since nothing changes in time.

## Summary

- $\partial_t\rho+\nabla\cdot\vec J=0$.
- Without accumulation: Kirchhoff's current law.
