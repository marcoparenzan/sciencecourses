# 3.4 Lenz's rule and inductance

**Question.** A coil resists changes of its current. Where does that come from?

**You need:** 2.8, 3.2. **You get:** the inductance of a solenoid and the RL transient.

## The idea

The current of a coil makes a flux through the coil itself, proportional to the current: $N\Phi = LI$. By Faraday a changing current induces

$$\mathcal E = -L\,\frac{dI}{dt} \tag{1}$$

against the change (Lenz). $L$ is the **inductance**. For a long solenoid ($N$ turns, length $l$, section $A$), $B=\mu_0NI/l$ gives $L=\mu_0N^2A/l$. A source $V$ with a resistor and a coil obeys $V = RI + L\,dI/dt$, so

$$I(t) = \frac VR\left(1-e^{-t/\tau}\right),\qquad\tau = \frac LR \tag{2}$$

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

1000 turns, 20 cm long, 2 cm radius, in series with 10 Ω, connected to 5 V.

```python
turns, length, area, R, volts = 1000, 0.2, np.pi * 0.02 ** 2, 10, 5
L = MU0 * turns ** 2 * area / length
tau = L / R
t = np.linspace(0, 5 * tau, 101)
plt.figure(figsize=(8, 4))
plt.plot(t * 1e3, volts / R * (1 - np.exp(-t / tau)), color=BLUE, linewidth=2, label='current (A)')
plt.plot(t * 1e3, volts * np.exp(-t / tau) / 10, color=ORANGE, linewidth=2, label='coil voltage (V) / 10')
plt.xlabel('time (ms)')
plt.legend(loc='center right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The inductance and the time constant.

```python
print(f'L = {L * 1e3:.3f} mH, tau = {tau * 1e3:.3f} ms')
print(f'current after one tau: {volts / R * (1 - np.exp(-1)):.4f} A of {volts / R:g} A')
```

```text
L = 7.896 mH, tau = 0.790 ms
current after one tau: 0.3161 A of 0.5 A
```

## Check

Solve $L\,dI/dt = V - RI$ step by step (the midpoint method) and compare with (2) at $t=\tau$.

```python
n = 1000
h, current = tau / n, 0.0
for i in range(n):
    half = current + h / 2 * (volts - R * current) / L
    current += h * (volts - R * half) / L
print(f'stepped {current:.6f} A, formula {volts / R * (1 - np.exp(-1)):.6f} A')
check(abs(current - volts / R * (1 - np.exp(-1))) < 1e-6, 'RL transient')
```

```text
stepped 0.316060 A, formula 0.316060 A
```

### Answer

The coil's own changing flux induces a voltage against the change, $-L\,dI/dt$. At the first instant it equals the source and no current flows; then the current grows with time constant $L/R$. Interrupting the current quickly makes $dI/dt$ huge, and so the voltage.

## Limits

The long solenoid formula overestimates a short coil. An iron core multiplies $L$ but saturates.

## Exercises

1. How does $L$ change if the turns are doubled in the same length?
2. Why do relay coils carry a diode in parallel?

### Solutions

1. Four times.
2. It gives the current a path when the switch opens, avoiding a voltage spike.

## Summary

- $L = N\Phi/I$, $\mathcal E=-L\,dI/dt$.
- RL time constant $L/R$.
