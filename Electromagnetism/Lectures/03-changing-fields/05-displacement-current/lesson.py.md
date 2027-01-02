# 3.5 Maxwell's term: the displacement current

**Question.** Ampère's law round the wire of a charging capacitor gives two answers. Which is right?

**You need:** 2.4, 2.8, 3.1. **You get:** the Ampère-Maxwell law.

## The idea

A loop round the wire can be spanned by a flat disc, crossed by the current $I$, or by a bag that passes **between the plates**, crossed by no current. Ampère's law cannot give both. Maxwell added a term:

$$\oint_C\vec B\cdot d\vec l = \mu_0 I + \mu_0\varepsilon_0\frac{d}{dt}\int_S\vec E\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

Between the plates $E=Q/\varepsilon_0A$, so $\varepsilon_0\,d(EA)/dt = dQ/dt = I$: the **displacement current** equals the current in the wire. Taking the divergence of the local form gives the continuity equation (3.1).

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

Round plates of radius 10 cm charged with a current of 1 A: $B$ at the distance $r$ from the axis, between the plates.

```python
current, R = 1, 0.1
r = np.linspace(0.001, 0.3, 150)

def field(s):
    return np.where(s < R, MU0 * current * s / (2 * np.pi * R * R), MU0 * current / (2 * np.pi * s))

plt.figure(figsize=(8, 4))
plt.plot(r * 100, field(r) * 1e6, color=BLUE, linewidth=2, label='between the plates')
plt.plot(r * 100, MU0 * current / (2 * np.pi * r) * 1e6, color=ORANGE, linewidth=1.5, linestyle='--', label='round the wire')
plt.xlabel('distance from the axis (cm)')
plt.ylabel('B (uT)')
plt.ylim(0, 8)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The capacitor charges through a resistor: $Q(t)=Q_0(1-e^{-t/\tau})$, here $Q_0 = 1\,\mu$C and $\tau = 1\,\mu$s. The current in the wire and $\varepsilon_0 A\,dE/dt$ between the plates:

```python
q0, tau, A, dt = 1e-6, 1e-6, np.pi * R * R, 1e-10

def Q(t):
    return q0 * (1 - np.exp(-t / tau))

def E_field(t):
    return Q(t) / (EPS0 * A)

for t in (0.5e-6, 1e-6, 2e-6):
    wire = q0 / tau * np.exp(-t / tau)
    displacement = EPS0 * A * (E_field(t + dt) - E_field(t - dt)) / (2 * dt)
    print(f't = {t * 1e6:g} us: wire {wire:.6f} A, between the plates {displacement:.6f} A')
    check(abs(wire - displacement) < 1e-6, 'displacement current')
```

```text
t = 0.5 us: wire 0.606531 A, between the plates 0.606531 A
t = 1 us: wire 0.367879 A, between the plates 0.367879 A
t = 2 us: wire 0.135335 A, between the plates 0.135335 A
```

## Check

The two surfaces on the same loop of radius 15 cm: one crosses the wire, one crosses all the electric flux.

```python
now = 1e-6
disc = MU0 * q0 / tau * np.exp(-now / tau)
rate = (E_field(now + dt) - E_field(now - dt)) / (2 * dt)
bag = MU0 * EPS0 * flux(lambda p: V(0, 0, np.full(p.shape[0], rate)), lambda u, v: V(u * np.cos(v), u * np.sin(v)), 0, R, 0, 2 * np.pi, 200)
print(f'mu0 I = {disc * 1e9:.3f} nT m, through the gap = {bag * 1e9:.3f} nT m')
check(abs(bag / disc - 1) < 1e-4, 'the two surfaces agree')
```

```text
mu0 I = 462.291 nT m, through the gap = 462.272 nT m
```

### Answer

Both, once the changing electric flux is counted: through the disc it is the current, through the bag the displacement current, and they are equal. "Ampère–Maxwell" and "Maxwell–Ampère" are this one law. A changing $\vec E$ makes $\vec B$ as a changing $\vec B$ makes $\vec E$, and that gives waves (part 5).

## Limits

The formulas ignore the fringing field at the edge of the plates. The displacement "current" moves no charge.

## Exercises

1. $B$ at the edge of the plates for 1 A?
2. At high frequency, does current "pass through" a capacitor?

### Solutions

1. $\mu_0/2\pi\cdot 0.1 = 2\ \mu$T.
2. No charge crosses the gap, but the displacement current carries the circuit on.

## Summary

- Ampère–Maxwell: currents and changing electric fields make $\vec B$.
- It is what makes charge conservation consistent.
