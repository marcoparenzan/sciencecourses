# 2.1 Coulomb's law

**Question.** Two charges push or pull each other. By how much, and how does it compare with gravity?

**You need:** 1.1. **You get:** the inverse square law and the size of the electric force.

## The idea

Two point charges at rest, a distance $r$ apart:

$$\vec F = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1q_2}{r^2}\,\hat r \tag{1}$$

Like charges repel, unlike charges attract. $\varepsilon_0 = 8.854\times10^{-12}$ F/m, so $K = 1/4\pi\varepsilon_0 \approx 8.99\times10^9$ N m²/C². The force on charge 2 is $q_2\vec E$, where $\vec E = Kq_1\hat r/r^2$ is the field of charge 1.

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

Two charges of $1\,\mu$C: the force against the distance.

```python
r = np.linspace(0.05, 0.5, 91)
plt.figure(figsize=(7, 4))
plt.plot(r, K * 1e-12 / r ** 2, color=BLUE, linewidth=2)
plt.xlabel('distance (m)')
plt.ylabel('force (N)')
plt.title('1 uC and 1 uC')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Doubling the distance divides the force by four.

```python
for d in (0.1, 0.2, 0.4):
    print(f'r = {d:g} m: F = {K * 1e-12 / d ** 2:.4f} N')
```

```text
r = 0.1 m: F = 0.8988 N
r = 0.2 m: F = 0.2247 N
r = 0.4 m: F = 0.0562 N
```

## Check

Electron and proton: the electric force over the gravitational one, $\dfrac{Ke^2}{G m_e m_p}$. The distance cancels. The denominator is about $10^{-67}$: not every number type can hold it.

```python
e, G, me, mp = 1.602176634e-19, 6.6743e-11, 9.1093837015e-31, 1.67262192369e-27
print(f'float32 gravity term {np.float32(G * me * mp):.2E}')
print(f'float64 gravity term {G * me * mp:.2E}')
ratio = K * e * e / (G * me * mp)
print(f'ratio {ratio:.4E}')
check(2.2e39 < ratio < 2.3e39, 'about 2.27e39')
```

```text
float32 gravity term 0.00E+00
float64 gravity term 1.02E-67
ratio 2.2687E+39
```

### Answer

The force follows (1): it falls with the square of the distance. Between an electron and a proton it is about $2.3\times10^{39}$ times the gravitational force. We do not notice it because matter is almost exactly neutral. In `float` the gravitational term becomes zero: the choice of number type matters.

## Limits

(1) holds for charges **at rest**, small compared with their distance. Moving charges also make magnetic fields, and changes travel at the speed of light (part 5).

## Exercises

1. Force between $+2$ nC and $-2$ nC at 1 cm?
2. What distance halves the force of two charges 10 cm apart?

### Solutions

1. $K\cdot 4\times10^{-18}/10^{-4} \approx 3.6\times10^{-4}$ N, attractive.
2. $10\sqrt2 \approx 14.1$ cm.

## Summary

- $F = Kq_1q_2/r^2$, along the line joining the charges.
- The electric force dwarfs gravity; neutrality hides it.
