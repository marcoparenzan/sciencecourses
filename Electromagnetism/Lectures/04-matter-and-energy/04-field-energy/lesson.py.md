# 4.4 Energy stored in the fields

**Question.** A charged capacitor and a coil with current hold energy. Where is it?

**You need:** 2.4, 2.8, 3.4. **You get:** the energy densities of the two fields.

## The idea

The energy can be counted in the fields themselves, per unit volume:

$$u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0} \tag{1}$$

Integrated over space it gives the familiar $CV^2/2$ of a capacitor and $LI^2/2$ of a coil.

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

A coaxial cable, inner radius 1 mm, outer 3 mm, carrying 1 A and held at 10 V: energy per metre in each shell of radius $r$. Both fall as $1/r$. The electric energy is much smaller here, so it is drawn twenty times larger.

```python
a, b, volts, current = 1e-3, 3e-3, 10, 1

def E_at(r):
    return volts / (r * np.log(b / a))

def B_at(r):
    return MU0 * current / (2 * np.pi * r)

radius = np.linspace(a, b, 101)
plt.figure(figsize=(8, 4))
plt.plot(radius * 1000, EPS0 * E_at(radius) ** 2 / 2 * 2 * np.pi * radius * 1e6 * 20, color=BLUE, linewidth=2, label='electric x 20')
plt.plot(radius * 1000, B_at(radius) ** 2 / (2 * MU0) * 2 * np.pi * radius * 1e6, color=ORANGE, linewidth=2, label='magnetic')
plt.xlabel('radius (mm)')
plt.ylabel('uJ per metre of cable and of radius')
plt.ylim(0, 120)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Add the shells. Then compare with $C'V^2/2$ and $L'I^2/2$, where per metre $C' = 2\pi\varepsilon_0/\ln(b/a)$ and $L' = \mu_0\ln(b/a)/2\pi$.

```python
n = 10000
h = (b - a) / n
r = a + (np.arange(n) + 0.5) * h
electric = np.sum(EPS0 * E_at(r) ** 2 / 2 * 2 * np.pi * r) * h
magnetic = np.sum(B_at(r) ** 2 / (2 * MU0) * 2 * np.pi * r) * h
capacitance, inductance = 2 * np.pi * EPS0 / np.log(b / a), MU0 * np.log(b / a) / (2 * np.pi)
print(f'electric: fields {electric * 1e9:.4f} nJ/m, C V^2 / 2 = {capacitance * volts ** 2 / 2 * 1e9:.4f} nJ/m')
print(f'magnetic: fields {magnetic * 1e9:.4f} nJ/m, L I^2 / 2 = {inductance * current ** 2 / 2 * 1e9:.4f} nJ/m')
```

```text
electric: fields 2.5319 nJ/m, C V^2 / 2 = 2.5319 nJ/m
magnetic: fields 109.8612 nJ/m, L I^2 / 2 = 109.8612 nJ/m
```

## Check

The two ways of counting agree.

```python
check(abs(electric / (capacitance * 50) - 1) < 1e-6 and abs(magnetic / (inductance / 2) - 1) < 1e-6, 'field energy')
print('both agree')
```

```text
both agree
```

### Answer

In the space where the fields are, with density (1). Counting it there gives the same totals as the circuit formulas, and it keeps making sense for waves, where there is no capacitor to hold it.

## Limits

Inside materials part of the energy goes into polarising them, and the formulas use $\vec D$ and $\vec H$. The energy of a point charge counted this way is infinite.

## Exercises

1. Energy density of a 1 T field?
2. And of $3\times10^6$ V/m, where air breaks down?

### Solutions

1. $1/2\mu_0 \approx 398$ kJ/m³.
2. $\approx 40$ J/m³: magnetic storage is far denser.

## Summary

- $u=\varepsilon_0E^2/2+B^2/2\mu_0$.
- Its integral is $CV^2/2$, $LI^2/2$.
