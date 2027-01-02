# 2.6 The field of a current: Biot and Savart

**Question.** Currents make magnetic fields. How is the field of a wire of any shape found?

**You need:** 1.1, 2.2. **You get:** the Biot-Savart sum, for a straight wire and a loop.

## The idea

A steady current $I$ is cut into pieces $I\,d\vec l$, and their fields add:

$$\vec B(\vec r) = \frac{\mu_0 I}{4\pi}\int \frac{d\vec l\times(\vec r-\vec r')}{|\vec r-\vec r'|^3} \tag{1}$$

with $\mu_0 \approx 4\pi\times10^{-7}$ H/m. It is the magnetic counterpart of Coulomb's law, with a cross product: the field goes **round** the current, by the right hand rule. Two results worth knowing: at a distance $r$ from a long wire $B = \mu_0 I/2\pi r$; on the axis of a loop of radius $R$, $B = \mu_0 I R^2/2(R^2+z^2)^{3/2}$.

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

A loop of radius 1 m around the $x$ axis, cut by the plane of the page at the two dots. Current 1 A.

```python
B = biot(lambda t: V(0, np.cos(t), np.sin(t)), 0, 2 * np.pi, 1)
plt.figure(figsize=(6, 6))
arrows(B, 2, 12)
for y in (-0.75, -0.45, -0.15, 0.15, 0.45, 0.75):
    field_line(B, 0, y, 2)
    field_line(B, 0, y, 2, sense=-1)
dot2(0, 1)
dot2(0, -1)
frame(2)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The loop on its axis, against the formula.

```python
for x in (0, 1, 3):
    print(f'x = {x} m: sum {B(V(x, 0))[0] * 1e9:.3f} nT, formula {MU0 / (2 * (1 + x * x) ** 1.5) * 1e9:.3f} nT')
```

```text
x = 0 m: sum 628.247 nT, formula 628.319 nT
x = 1 m: sum 222.119 nT, formula 222.144 nT
x = 3 m: sum 19.867 nT, formula 19.869 nT
```

## Check

A straight wire along $z$, 200 m long, seen from 0.5 m.

```python
wire = biot(lambda t: V(0, 0, np.sinh(t)), -np.arcsinh(100), np.arcsinh(100), 1, 2000)
total, formula = wire(V(0.5, 0))[1], MU0 / (2 * np.pi * 0.5)
print(f'sum {total * 1e9:.3f} nT, long wire {formula * 1e9:.3f} nT')
check(abs(total / formula - 1) < 1e-3, 'long wire')
```

```text
sum 399.995 nT, long wire 400.000 nT
```

### Answer

Cut the wire into short pieces and add (1). The field circles the wire; a loop gathers it into a beam through the middle, the shape of a small magnet's field.

## Limits

(1) is for **steady** currents. A single piece of wire is not a current on its own: only closed circuits (or wires going to infinity) make sense.

## Exercises

1. Field at the centre of a loop of radius 10 cm with 1 A?
2. Two parallel wires carry current the same way: where is the field zero?

### Solutions

1. $\mu_0/0.2 \approx 6.3\ \mu$T.
2. Half way between them.

## Summary

- $d\vec B \propto I\,d\vec l\times\hat r/r^2$.
- Long wire $\mu_0I/2\pi r$; the field goes round the current.
