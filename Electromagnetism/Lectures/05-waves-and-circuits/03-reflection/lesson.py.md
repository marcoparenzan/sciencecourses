# 5.3 Reflection at an interface

**Question.** How much of a wave is reflected where the material changes?

**You need:** 4.6, 5.1. **You get:** the Fresnel coefficients at normal incidence, seen in a simulation.

## The idea

In a material with $\varepsilon_r$ the speed is $c/n$, $n=\sqrt{\varepsilon_r}$, and $B = nE/c$. At an interface the tangential $E$ and $H$ are continuous (4.6). For an incident amplitude 1, reflected $r$, transmitted $t$: $1+r=t$ and $n_1(1-r) = n_2t$, hence

$$r = \frac{n_1-n_2}{n_1+n_2},\qquad t = \frac{2n_1}{n_1+n_2} \tag{1}$$

The power fractions are $R=r^2$ and $T=(n_2/n_1)\,t^2$, with $R+T=1$.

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

A pulse meets, at cell 400, a material with $\varepsilon_r = 4$ ($n=2$).

```python
def wave(eps, courant, steps, centre, width):
    """Ey and c Bz on two grids half a cell apart, stepped in turn (the Yee scheme). c = 1, dx = 1, dt = courant."""
    i = np.arange(len(eps))
    e = np.exp(-((i - centre) / width) ** 2)
    # the magnetic field half a step later and half a cell further: a pulse moving to the right
    h = np.exp(-((i + 0.5 - centre - courant / 2) / width) ** 2) * np.sqrt(eps)
    for s in range(steps):
        e[1:] -= courant / eps[1:] * (h[1:] - h[:-1])
        h[:-1] -= courant * (e[1:] - e[:-1])
    return e, h

eps = np.where(np.arange(800) < 400, 1.0, 4.0)
before = wave(eps, 0.5, 200, 200, 30)[0]
after = wave(eps, 0.5, 800, 200, 30)[0]
plt.figure(figsize=(9, 4))
plt.plot(np.arange(800), before, color=GRAY, linewidth=2, label='before')
plt.plot(np.arange(800), after, color=BLUE, linewidth=2, label='after')
plt.plot([400, 400], [-0.5, 1.1], color=ORANGE, linewidth=2, linestyle='--', label='interface')
plt.xlabel('cell')
plt.ylabel('E')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The amplitudes of the two pulses after the interface, against (1).

```python
reflected, transmitted = after[:400].min(), after[400:].max()
print(f'reflected {reflected:.3f} (formula {(1 - 2) / 3:.3f}), transmitted {transmitted:.3f} (formula {2 / 3:.3f})')
```

```text
reflected -0.334 (formula -0.333), transmitted 0.666 (formula 0.667)
```

## Check

Energy: $R+T=1$. And glass, $n=1.5$, reflects four per cent per face.

```python
for n2 in (1.5, 2.0):
    r, t = (1 - n2) / (1 + n2), 2 / (1 + n2)
    print(f'n = {n2:g}: R = {r * r:.3f}, T = {n2 * t * t:.3f}')
    check(abs(r * r + n2 * t * t - 1) < 1e-12, 'R + T = 1')
check(abs(reflected + 1 / 3) < 0.01 and abs(transmitted - 2 / 3) < 0.01, 'simulation')
```

```text
n = 1.5: R = 0.040, T = 0.960
n = 2: R = 0.111, T = 0.889
```

### Answer

A fraction $\big((n_1-n_2)/(n_1+n_2)\big)^2$ of the power. Going into the denser material the reflected pulse is inverted, and the transmitted one is smaller and shorter, because it travels more slowly. The same formulas, with impedances, describe a cable with a wrong termination.

## Limits

Normal incidence only. At an angle the result depends on the polarisation, and beyond a critical angle all is reflected.

## Exercises

1. $r$ when $n_1 = n_2$?
2. $R$ from water ($n=1.33$) into air?

### Solutions

1. Zero: no interface.
2. $(0.33/2.33)^2 \approx 0.020$, the same in both directions.

## Summary

- $r=(n_1-n_2)/(n_1+n_2)$.
- Boundary conditions decide what crosses.
