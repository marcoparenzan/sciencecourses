# 3.2 Faraday's law of induction

**Question.** A magnet passes through a coil. What voltage appears, and why?

**You need:** 1.3, 2.7. **You get:** the induced electromotive force as the rate of change of flux.

## The idea

The **electromotive force** round a loop equals minus the rate of change of the magnetic flux through it:

$$\mathcal E = -\frac{d\Phi_B}{dt},\qquad\Phi_B=\int_S\vec B\cdot d\vec A \tag{1}$$

With $N$ turns, $\mathcal E = -N\,d\Phi/dt$. It does not matter **why** the flux changes: the field changes, the loop moves or turns. The minus sign is Lenz's rule: the induced current opposes the change.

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

A small magnet (dipole moment $m = 1$ A m²) moves along the axis of a loop of radius 5 cm at 1 m/s. On the axis the flux through the loop is $\Phi = \mu_0 m R^2/2(R^2+z^2)^{3/2}$.

```python
def phi(z):
    return MU0 * 1 * 0.05 ** 2 / (2 * (0.05 ** 2 + z ** 2) ** 1.5)

speed, dt = 1, 1e-5
t = np.linspace(-0.25, 0.25, 501)
emf = -(phi(speed * (t + dt)) - phi(speed * (t - dt))) / (2 * dt)
plt.figure(figsize=(8, 6))
plt.subplot(2, 1, 1)
plt.plot(t, phi(speed * t) * 1e6, color=BLUE, linewidth=2)
plt.title('flux through the loop (uWb)')
plt.subplot(2, 1, 2)
plt.plot(t, emf * 1e3, color=ORANGE, linewidth=2)
plt.title('emf in one turn (mV)')
plt.xlabel('time (s)')
plt.tight_layout()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The peak voltage of a 100 turn coil at two speeds, and the sum of the voltage over the whole pass.

```python
for v in (1, 2):
    e = -100 * (phi(v * (t + dt)) - phi(v * (t - dt))) / (2 * dt)
    print(f'{v} m/s: peak {e.max() * 1e3:.1f} mV')
integral = np.sum(emf) * (t[1] - t[0])
print(f'integral of the emf over the pass: {abs(integral) * 1e9:.1f} nV s')
```

```text
1 m/s: peak 21.6 mV
2 m/s: peak 43.1 mV
integral of the emf over the pass: 0.0 nV s
```

## Check

The flux formula against the sum of the dipole field over the disc, at $z = 3$ cm.

```python
def dipole(p):
    d = p - V(0, 0, 0.03)
    r = norm(d)
    n = d / r[:, None]
    return MU0 / (4 * np.pi * r ** 3)[:, None] * (3 * n[:, 2:3] * n - V(0, 0, 1))

total = flux(dipole, lambda u, v: V(u * np.cos(v), u * np.sin(v)), 0, 0.05, 0, 2 * np.pi, 100)
print(f'sum over the disc {total * 1e6:.3f} uWb, formula {phi(0.03) * 1e6:.3f} uWb')
check(abs(total / phi(0.03) - 1) < 1e-3, 'flux of a dipole')
```

```text
sum over the disc 7.922 uWb, formula 7.923 uWb
```

### Answer

A pulse up and a pulse down: while the magnet approaches the flux grows, while it leaves the flux falls, and the voltage has opposite signs. Twice the speed gives twice the voltage for half the time; the integral over the pass is zero because the flux starts and ends at zero.

## Limits

The magnet is treated as a point dipole, good when it is much smaller than the coil. The current induced in a closed coil also brakes the magnet (3.4), ignored here.

## Exercises

1. A 10 cm² loop in a field that grows by 0.5 T in 10 ms. Voltage?
2. A loop moves in a uniform field without turning. Voltage?

### Solutions

1. $10^{-3}\cdot 0.5/0.01 = 50$ mV.
2. Zero: the flux does not change.

## Summary

- $\mathcal E=-N\,d\Phi/dt$.
- Only the change of flux matters.
