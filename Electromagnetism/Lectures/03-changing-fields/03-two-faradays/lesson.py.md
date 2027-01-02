# 3.3 Moving loops and changing fields

**Question.** A voltage appears when the loop moves and when the field changes. Is it the same physics?

**You need:** 1.5, 3.2. **You get:** motional emf and the induced electric field.

## The idea

Two mechanisms, one flux rule:

- the **conductor moves** in a fixed field: its charges feel $q\,\vec v\times\vec B$, and $\mathcal E = \oint(\vec v\times\vec B)\cdot d\vec l$;
- the **field changes** and nothing moves: there must be an electric field,

$$\oint_{\partial S}\vec E\cdot d\vec l = -\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec E = -\frac{\partial\vec B}{\partial t} \tag{1}$$

(1) is the **Maxwell–Faraday** equation. It holds with or without a wire. Faraday's law for circuits (3.2) is (1) plus the motional part.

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

Inside a long solenoid of radius 1 m the field grows at 1 T/s, outside it is zero. The induced $\vec E$ circles the axis.

```python
def E(p):
    r2 = p[..., 0] ** 2 + p[..., 1] ** 2
    f = np.where(r2 < 1, 0.5, 0.5 / r2)
    return V(p[..., 1] * f, -p[..., 0] * f)

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(E, 2, 12)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
frame(2)
plt.title('induced E when B (out of the page) grows')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The curl is $-dB/dt$ inside and zero outside, yet the circulation outside is not zero: the loop surrounds the changing flux.

```python
print(f'curl inside  (r = 0.5): {curl(E, V(0.5, 0))[2]:.3f}')
print(f'curl outside (r = 1.5): {abs(curl(E, V(1.5, 0))[2]):.3f}')
for r in (0.5, 1.5, 3):
    print(f'circulation at r = {r:g}: {line_integral(E, ring(0, 0, r), 0, 2 * np.pi):.3f}')
```

```text
curl inside  (r = 0.5): -1.000
curl outside (r = 1.5): 0.000
circulation at r = 0.5: -0.785
circulation at r = 1.5: -3.142
circulation at r = 3: -3.142
```

## Check

The other mechanism: a bar of length 0.2 m slides on rails at 3 m/s in 0.5 T. The force per charge, and the change of the area, give the same voltage.

```python
length, v, b = 0.2, 3, 0.5

def per_charge(p):
    return np.cross(V(v, 0), V(0, 0, b)) * np.ones(p.shape)

by_force = line_integral(per_charge, lambda s: V(0, s), 0, length)

def area(time):
    return (1 + v * time) * length

by_flux = -b * (area(0.1) - area(0)) / 0.1
print(f'v x B along the bar {by_force:.3f} V, -dPhi/dt {by_flux:.3f} V')
check(abs(by_force - by_flux) < 1e-9, 'motional emf')
```

```text
v x B along the bar -0.300 V, -dPhi/dt -0.300 V
```

### Answer

Two mechanisms that give the same number. A moving conductor: the magnetic force on its charges. A changing field: a new electric field whose circulation is not zero. Which is which depends on the observer, and that observation led to relativity.

## Limits

The flux rule can mislead when the path of the current jumps from one conductor to another (sliding contacts on a disc): then use the force law directly.

## Exercises

1. Induced $E$ at 0.5 m from the axis for $dB/dt = 2$ T/s, inside.
2. Why has a transformer no moving parts?

### Solutions

1. $r/2\cdot dB/dt = 0.5$ V/m.
2. The primary's alternating current changes the flux, which is enough.

## Summary

- $\nabla\times\vec E=-\partial_t\vec B$.
- Induced electric fields are not gradients: voltage depends on the path.
