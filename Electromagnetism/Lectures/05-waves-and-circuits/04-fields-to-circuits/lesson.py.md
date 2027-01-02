# 5.4 From fields to circuits

**Question.** Circuit theory never mentions E and B. When is that allowed?

**You need:** 3.1, 3.3, 4.4, 4.5. **You get:** the condition for lumped circuits, and the impedance of a cable.

## The idea

Kirchhoff's laws are Maxwell's equations with two assumptions:

- **KCL** is continuity (3.1) with no charge piling up at the nodes;
- **KVL** is $\oint\vec E\cdot d\vec l = 0$, true if no changing flux crosses the loops of the circuit;

and the changing fields are kept **inside** the components: $\vec E$ in capacitors, $\vec B$ in inductors. All this needs the circuit to be much smaller than the wavelength, $\lambda = c/f$. A useful rule: size below $\lambda/10$.

Beyond it, a cable has capacitance and inductance per metre, and behaves as a **transmission line** with

$$Z_0 = \sqrt{L'/C'},\qquad v = 1/\sqrt{L'C'} \tag{1}$$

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

The largest size that can be treated as lumped, against the frequency.

```python
decades = np.linspace(1, 10, 91)
plt.figure(figsize=(8, 4))
plt.plot(decades, np.log10(C0 / 10 ** decades / 10), color=BLUE, linewidth=2)
plt.xlabel('log10 of the frequency (Hz)')
plt.ylabel('log10 of lambda / 10 (m)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The phase difference between the ends of 10 cm of wire.

```python
for f in (50, 1e6, 100e6, 2.4e9):
    print(f'f = {f:10.3g} Hz: lambda = {C0 / f:10.3g} m, phase along 10 cm = {360 * 0.1 * f / C0:8.3f} degrees')
```

```text
f =         50 Hz: lambda =      6e+06 m, phase along 10 cm =    0.000 degrees
f =      1e+06 Hz: lambda =        300 m, phase along 10 cm =    0.120 degrees
f =      1e+08 Hz: lambda =          3 m, phase along 10 cm =   12.008 degrees
f =    2.4e+09 Hz: lambda =      0.125 m, phase along 10 cm =  288.199 degrees
```

## Check

The coaxial cable of 4.4 in air, outer over inner radius $b/a = 3$.

```python
cap, ind = 2 * np.pi * EPS0 / np.log(3), MU0 * np.log(3) / (2 * np.pi)
print(f"C' = {cap * 1e12:.2f} pF/m, L' = {ind * 1e9:.2f} nH/m")
print(f'Z0 = {np.sqrt(ind / cap):.2f} ohm, v = {1 / np.sqrt(ind * cap) / C0:.6f} c')
check(abs(np.sqrt(ind / cap) - 59.96 * np.log(3)) < 0.05, 'Z0')
```

```text
C' = 50.64 pF/m, L' = 219.72 nH/m
Z0 = 65.87 ohm, v = 1.000000 c
```

### Answer

When the circuit is small compared with the wavelength: then every part sees the same instant, and voltages and currents are enough. At mains frequency the wavelength is 6000 km, so a building is small; at 2.4 GHz a few centimetres already need the fields, or at least the transmission line. The signal in a cable travels at the speed of light of its insulator: it is the field that moves.

## Limits

The $\lambda/10$ rule is a convention; what is acceptable depends on the accuracy wanted. Real circuits also radiate and couple through stray capacitance and inductance.

## Exercises

1. Is a 30 cm board lumped at 1 MHz? At 1 GHz?
2. What changes in the coax if it is filled with $\varepsilon_r = 2.25$?

### Solutions

1. Yes ($\lambda = 300$ m); no ($\lambda = 30$ cm).
2. $C'$ grows by 2.25, $Z_0$ and $v$ fall by 1.5.

## Summary

- Circuit laws are the slow limit of Maxwell's equations.
- Size below $\lambda/10$, otherwise think of waves.
