# 1.2 Along a path: line integrals and circulation

**Question.** Half of the laws contain a sum along a closed curve. What does it measure?

**You need:** 1.1. **You get:** the line integral and the circulation, computed.

## The idea

Cut a path into small steps $d\vec l$. At each one take the part of the field **along** the step, and add:

$$\int_C \vec F \cdot d\vec l \approx \sum_i \vec F(\vec r_{i+1/2}) \cdot (\vec r_{i+1} - \vec r_i) \tag{1}$$

If $\vec F$ is a force, this is the work. On a **closed** path it is the **circulation** $\oint_C \vec F\cdot d\vec l$: how much the field goes round.

A field that is the gradient of a potential, $\vec F = \nabla f$, gives $f(\text{end}) - f(\text{start})$: the path does not matter and the circulation is zero.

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

Two fields and the unit circle: one goes round, one goes out.

```python
def swirl(p):
    return V(-p[..., 1], p[..., 0])

def out(p):
    return V(p[..., 0], p[..., 1])

plt.figure(figsize=(10, 5))
t = np.linspace(0, 2 * np.pi, 241)
for i, (F, title) in enumerate(((swirl, 'swirl (-y, x)'), (out, 'outflow (x, y)'))):
    plt.subplot(1, 2, i + 1)
    arrows(F, 1.6, 11)
    plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
    frame(1.6)
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Circulation round circles of three radii.

```python
for radius in (0.5, 1.0, 2.0):
    s = line_integral(swirl, ring(0, 0, radius), 0, 2 * np.pi)
    o = line_integral(out, ring(0, 0, radius), 0, 2 * np.pi)
    print(f'radius {radius:g}: swirl {s:.3f} (2 pi r^2 = {2 * np.pi * radius * radius:.3f}), outflow {abs(o):.3f}')
```

```text
radius 0.5: swirl 1.571 (2 pi r^2 = 1.571), outflow 0.000
radius 1: swirl 6.283 (2 pi r^2 = 6.283), outflow 0.000
radius 2: swirl 25.133 (2 pi r^2 = 25.133), outflow 0.000
```

## Check

$(x,y) = \nabla\,\frac{x^2+y^2}{2}$, so from $(1,0)$ to $(0,2)$ any path gives $\frac{4-1}{2} = 1.5$.

```python
def straight(t):
    return V(1 - t, 2 * t)

def corner(t):
    return V(np.where(t < 0.5, 1 - 2 * t, 0), np.where(t < 0.5, 0, 4 * t - 2))

a, b = line_integral(out, straight, 0, 1), line_integral(out, corner, 0, 1)
print(f'straight {a:.3f}, through the origin {b:.3f}')
check(abs(a - 1.5) < 1e-6 and abs(b - 1.5) < 1e-6, 'the path does not matter')
```

```text
straight 1.500, through the origin 1.500
```

### Answer

The circulation measures how much the field runs along the loop. The swirl has circulation $2\pi r^2$, twice the area of the circle (1.5 explains the 2); the outflow has none, whatever the radius. Faraday's law and Ampère's law are statements about circulations, of $\vec E$ and of $\vec B$.

## Limits

The sum is an approximation: halving the step divides the error by about four on a smooth path. A corner or a field that blows up on the path needs more care.

## Exercises

1. What is the circulation of a constant field round any closed path?
2. What happens to the integral if the path is walked backwards?

### Solutions

1. Zero: a constant field is the gradient of $\vec F\cdot\vec r$.
2. It changes sign.

## Summary

- $\int_C \vec F\cdot d\vec l$ adds the part of the field along the path.
- Round a closed path it is the circulation.
- Gradient fields have zero circulation.
