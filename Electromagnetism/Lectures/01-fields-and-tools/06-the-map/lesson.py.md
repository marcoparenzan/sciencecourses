# 1.6 The map of the laws

**Question.** Lists of "the laws of electromagnetism" have eight, twelve or more entries. How many are independent?

**You need:** 1.2 to 1.5. **You get:** the plan of the course.

## The idea

The core is **four equations and one force**. In integral form, and at a point:

| Law | Integral form | Local form | Lesson |
|---|---|---|---|
| Gauss, electric | $\oint\vec E\cdot d\vec A = q/\varepsilon_0$ | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | 2.3 |
| Gauss, magnetic | $\oint\vec B\cdot d\vec A = 0$ | $\nabla\cdot\vec B=0$ | 2.7 |
| Faraday | $\oint\vec E\cdot d\vec l = -\int\partial_t\vec B\cdot d\vec A$ | $\nabla\times\vec E=-\partial_t\vec B$ | 3.3 |
| Ampère–Maxwell | $\oint\vec B\cdot d\vec l = \mu_0 I+\mu_0\varepsilon_0\int\partial_t\vec E\cdot d\vec A$ | $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ | 3.5 |
| Lorentz force | | $\vec F=q(\vec E+\vec v\times\vec B)$ | 4.1 |

The others **follow** or describe **matter**:

- Coulomb's law is the static field of a point charge (2.1); charge conservation follows from Gauss and Ampère–Maxwell (3.5);
- Poynting's theorem (energy, 4.5) and the boundary conditions (4.6) follow from the four;
- Ohm's law $\vec J=\sigma\vec E$ is a property of some materials, not a law of the fields (4.3);
- "Maxwell–Ampère" and "Ampère–Maxwell" are one equation under two names.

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

A check that ties two of the tools together: the field of a fluid that goes round and out, $\vec F=(x-y,\;x+y,\;0)$.

```python
def F(p):
    return V(p[..., 0] - p[..., 1], p[..., 0] + p[..., 1])

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(F, 1.6, 11)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
frame(1.6)
plt.title('the outflow is flux, the turning is circulation')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The two local numbers of the field. Each of Maxwell's four equations fixes one of them, for $\vec E$ or for $\vec B$.

```python
p0 = V(0.4, -0.3)
print(f'divergence {divergence(F, p0):.3f}')
c = curl(F, p0)
print(f'curl ({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})')
```

```text
divergence 2.000
curl (0.000, 0.000, 2.000)
```

## Check

The circulation round the unit circle is the curl times the area, $2\pi$.

```python
around = line_integral(F, ring(0, 0, 1), 0, 2 * np.pi)
print(f'circulation {around:.3f}')
check(abs(around - 2 * np.pi) < 1e-4, 'Stokes on the unit disc')
```

```text
circulation 6.283
```

### Answer

Four field equations and one force law. A vector field is pinned down, with suitable conditions far away, by its divergence and its curl: that is why there are two equations for $\vec E$ and two for $\vec B$. The rest of the usual lists are consequences, special cases or properties of materials.

## Limits

This is **classical** electromagnetism. Very weak light and atoms need quantum theory. Inside materials the equations are usually written with $\vec D$ and $\vec H$ (4.6).

## Exercises

1. Which of the four equations contain a time derivative?
2. Which ones involve the sources $\rho$ and $\vec J$?

### Solutions

1. Faraday and Ampère–Maxwell.
2. Gauss electric ($\rho$) and Ampère–Maxwell ($\vec J$).

## Summary

- Four equations say how fields are made; the Lorentz force says what they do.
- Divergence and curl are the two things a law can fix.
