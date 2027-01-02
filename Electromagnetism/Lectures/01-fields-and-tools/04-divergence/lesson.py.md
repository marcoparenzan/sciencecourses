# 1.4 Divergence: what is born at a point

**Question.** The flux out of a closed surface is a fact about the whole surface. Is there a local version?

**You need:** 1.3. **You get:** the divergence and the divergence theorem.

## The idea

Take a very small volume round a point. The flux out of it, **per unit volume**, is the **divergence**:

$$\nabla\cdot\vec F = \lim_{V\to 0}\frac{1}{V}\oint_{\partial V}\vec F\cdot d\vec A = \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z} \tag{1}$$

Positive: a source. Negative: a sink. Zero: what enters leaves.

Adding small volumes, the inner faces cancel in pairs and only the outer surface remains. This is the **divergence theorem**:

$$\oint_{\partial V}\vec F\cdot d\vec A = \int_V \nabla\cdot\vec F\,dV \tag{2}$$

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

The field $\vec F = (x^2, 0, 0)$ grows with $x$: more leaves a small box than enters it.

```python
def F(p):
    return V(p[..., 0] ** 2, 0, 0)

x = np.linspace(0, 2, 101)
plt.figure(figsize=(7, 4))
plt.plot(x, x ** 2, color=BLUE, linewidth=2, label='F_x = x^2')
plt.plot(x, 2 * x, color=ORANGE, linewidth=2, label='divergence = 2x')
plt.xlabel('x')
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Flux out of a small sphere round $(1,0,0)$, divided by its volume, as the sphere shrinks.

```python
for radius in (0.5, 0.1, 0.01):
    volume = 4 * np.pi * radius ** 3 / 3
    print(f'radius {radius:4g}: flux / volume = {sphere_flux(F, V(1, 0), radius) / volume:.3f}')
print(f'derivative at the point: {divergence(F, V(1, 0)):.3f}')
```

```text
radius  0.5: flux / volume = 2.000
radius  0.1: flux / volume = 2.000
radius 0.01: flux / volume = 2.000
derivative at the point: 2.000
```

## Check

The theorem on the cube $[0,1]^3$ for $\vec F=(x^2,0,0)$: only the faces $x=0$ and $x=1$ count, and $\int 2x\,dV = 1$.

```python
right = flux(F, lambda u, v: V(1, u, v), 0, 1, 0, 1)
left = flux(F, lambda u, v: V(0, v, u), 0, 1, 0, 1)
n = 40
inside = sum(divergence(F, V((i + 0.5) / n, 0.5, 0.5)) for i in range(n)) / n
print(f'flux {right + left:.3f}, volume integral {inside:.3f}')
check(abs(right + left - inside) < 1e-6, 'divergence theorem')
```

```text
flux 1.000, volume integral 1.000
```

### Answer

The local version of the flux is the divergence: flux per unit volume, computed with three derivatives. The divergence theorem turns every law about a closed surface into a law at each point, and back.

## Limits

The limit needs a field with derivatives. At a point charge the field is not defined: the divergence is zero around it, and all the flux comes from the point itself (2.3).

## Exercises

1. Divergence of $(x,y,z)$?
2. Divergence of $(-y,x,0)$?

### Solutions

1. 3.
2. 0: it only goes round.

## Summary

- $\nabla\cdot\vec F$ is the flux out per unit volume.
- Divergence theorem: surface flux equals the sum of the divergence inside.
