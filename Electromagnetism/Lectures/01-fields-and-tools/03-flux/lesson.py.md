# 1.3 Through a surface: flux

**Question.** Gauss's laws speak of the flux through a closed surface. How is a flux computed?

**You need:** 1.1. **You get:** the flux through flat and curved surfaces.

## The idea

Flux counts how much of a field crosses a surface. Cut the surface into small pieces of area $dA$ with normal $\hat n$, take the part of the field **along the normal**, and add:

$$\Phi = \int_S \vec F\cdot d\vec A = \int_S \vec F\cdot\hat n\,dA \tag{1}$$

If $\vec F$ is the velocity of water, $\Phi$ is litres per second. A uniform field through a flat surface of area $A$ tilted by $\theta$ gives $\Phi = F A\cos\theta$. For a closed surface the normal points **out**.

With a surface $\vec s(u,v)$, the piece of area with its normal is $d\vec A = \partial_u\vec s \times \partial_v \vec s \; du\,dv$.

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

The flux of a uniform field through a tilted square: only the shadow of the square across the field counts.

```python
plt.figure(figsize=(6, 5))
for k in range(-3, 4):
    plt.quiver([-1.6], [0.4 * k], [3.2], [0], angles='xy', scale_units='xy', scale=1, color=GRAY)
tilt = np.pi / 3
plt.plot([-np.sin(tilt), np.sin(tilt)], [-np.cos(tilt), np.cos(tilt)], color=BLUE, linewidth=3, label='surface')
plt.quiver([0], [0], [0.9 * np.cos(tilt)], [-0.9 * np.sin(tilt)], angles='xy', scale_units='xy', scale=1, color=ORANGE, label='normal')
frame(1.8)
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A field of strength 1 along $x$, a unit square tilted by several angles.

```python
def uniform(p):
    return V(np.ones(p.shape[:-1]), 0, 0)

for degrees in (0, 30, 60, 90):
    a = degrees * np.pi / 180
    phi = flux(uniform, lambda u, v: V(-u * np.sin(a), u * np.cos(a), v), 0, 1, 0, 1)
    c = np.cos(a)
    print(f'angle {degrees:2}: flux {0 if abs(phi) < 1e-9 else phi:.3f}, cosine {0 if abs(c) < 1e-9 else c:.3f}')
```

```text
angle  0: flux 1.000, cosine 1.000
angle 30: flux 0.866, cosine 0.866
angle 60: flux 0.500, cosine 0.500
angle 90: flux 0.000, cosine 0.000
```

## Check

Through a **closed** sphere: the field $(x,y,z)$ is normal to it everywhere, so the flux is $r \cdot 4\pi r^2$. A uniform field enters on one side and leaves on the other.

```python
def radial(p):
    return p

r = 1.5
total, through = sphere_flux(radial, V(0, 0), r), sphere_flux(uniform, V(0, 0), r)
print(f'radial field {total:.2f}, expected {4 * np.pi * r ** 3:.2f}')
print(f'uniform field {abs(through):.3f}')
check(abs(total - 4 * np.pi * r ** 3) < 0.01 and abs(through) < 1e-6, 'flux through a sphere')
```

```text
radial field 42.40, expected 42.41
uniform field 0.000
```

### Answer

Flux is the sum of the normal component times area. Tilting the surface scales it by the cosine of the angle; through a closed surface, what enters counts negative and what leaves positive. A uniform field gives zero through any closed surface.

## Limits

An open surface has two sides, and the sign depends on which normal is chosen. Surfaces with corners are computed face by face.

## Exercises

1. Flux of the uniform field through a unit square parallel to it?
2. What is the flux of $(x,y,z)$ through a sphere of radius 2?

### Solutions

1. Zero.
2. $4\pi\cdot 2^3 = 32\pi$.

## Summary

- Flux adds the normal component over a surface.
- Closed surfaces use the outward normal.
- Net flux through a closed surface is what is produced inside (1.4).
