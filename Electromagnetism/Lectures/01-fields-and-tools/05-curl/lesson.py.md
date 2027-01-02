# 1.5 Curl: how much a field turns

**Question.** The circulation is a fact about a whole loop. Is there a local version?

**You need:** 1.2, 1.4. **You get:** the curl and Stokes' theorem.

## The idea

Take a very small loop of area $A$ with normal $\hat n$. The circulation **per unit area** is the component of the **curl** along $\hat n$:

$$(\nabla\times\vec F)\cdot\hat n = \lim_{A\to 0}\frac1A\oint_{\partial A}\vec F\cdot d\vec l \tag{1}$$

$$\nabla\times\vec F = \Big(\partial_yF_z-\partial_zF_y,\;\partial_zF_x-\partial_xF_z,\;\partial_xF_y-\partial_yF_x\Big) \tag{2}$$

Adding small loops, the inner sides cancel and only the rim remains: **Stokes' theorem**

$$\oint_{\partial S}\vec F\cdot d\vec l = \int_S(\nabla\times\vec F)\cdot d\vec A \tag{3}$$

The direction of the rim and the normal follow the right hand rule.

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

A shear flow, $\vec F = (y, 0)$: nothing goes visibly round, yet a small paddle wheel would turn.

```python
def shear(p):
    return V(p[..., 1], 0, 0)

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
for k in range(-5, 6):
    if k != 0:
        plt.quiver([-0.5], [0.3 * k], [0.5 * 0.3 * k], [0], angles='xy', scale_units='xy', scale=1, color=GRAY)
plt.plot(0.4 * np.cos(t), 0.4 * np.sin(t), color=ORANGE, linewidth=2)
frame(1.8)
plt.title('shear (y, 0) and a loop')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Circulation over area for shrinking loops, then the derivative formula.

```python
for radius in (0.5, 0.1, 0.01):
    ratio = line_integral(shear, ring(0.3, 0.2, radius), 0, 2 * np.pi) / (np.pi * radius ** 2)
    print(f'radius {radius:4g}: circulation / area = {ratio:.3f}')
c = curl(shear, V(0.3, 0.2))
print(f'z component of the curl: {c[2]:.3f}')
```

```text
radius  0.5: circulation / area = -1.000
radius  0.1: circulation / area = -1.000
radius 0.01: circulation / area = -1.000
z component of the curl: -1.000
```

## Check

Stokes on a **curved** surface: the upper half sphere has the unit circle as its rim. The field is $(-y, x, z)$.

```python
def G(p):
    return V(-p[..., 1], p[..., 0], p[..., 2])

def curl_of_G(p):
    return V(np.zeros(p.shape[:-1]), 0, 2)

check(np.max(np.abs(curl(G, V(0.4, 0.1, 0.7)) - np.array([0, 0, 2]))) < 1e-6, 'curl of G')
rim = line_integral(G, ring(0, 0, 1), 0, 2 * np.pi)
dome = flux(curl_of_G, sphere(V(0, 0), 1), 0, np.pi / 2, 0, 2 * np.pi, 60)
print(f'round the rim {rim:.3f}, through the dome {dome:.3f}')
check(abs(rim - dome) < 0.01, 'Stokes')
```

```text
round the rim 6.283, through the dome 6.281
```

### Answer

The local version of the circulation is the curl: circulation per unit area, a vector along the axis of rotation. The shear has curl $-1$: a field can turn locally without any closed line. Stokes' theorem lets the same law be written on a loop or at a point, and it does not matter which surface spans the loop.

## Limits

Curl and divergence need derivatives, which magnify noise in measured data. The integral forms are steadier.

## Exercises

1. Curl of $(x,y,z)$?
2. Why is $\nabla\cdot(\nabla\times\vec F)=0$?

### Solutions

1. Zero.
2. By (3), the flux of a curl through a closed surface is the circulation round an empty rim.

## Summary

- $\nabla\times\vec F$ is the circulation per unit area.
- Stokes: circulation round the rim equals the flux of the curl.
