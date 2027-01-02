# 10.3 Energy and momentum as one

**Question.** What replaces Newton when speeds approach c?

**You need:** 10.1. **You get:** the four-momentum and E = mc².

## The idea

$p^\mu=(E/c,\vec p)=(\gamma mc,\gamma m\vec v)$ transforms like $(ct,\vec r)$. Its square is the same in every frame:

$$E^2=(pc)^2+(mc^2)^2 \tag{1}$$

At rest $E=mc^2$; the kinetic energy is $(\gamma-1)mc^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Momentum(mass, β)` is the four-momentum; `Boost` transforms it.

```python
import numpy as np
import matplotlib.pyplot as plt
import electromagnetics as em          # the equations: MathemaSharp.Electromagnetics

BLUE, ORANGE, GREEN, PURPLE, GRAY = '#2a78d6', '#eb6834', '#1b9e5a', '#8250c4', '#8c8c8c'
C0, EPS0, MU0, QE, ME, MP, GRAV, K = em.Constants.All()

def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)

def V(x, y, z=0.0):
    return np.array([x, y, z], dtype=float)

def norm(a):
    return np.sqrt(np.sum(a * a, axis=-1))

# Drawing. Arrows of the same length on a grid of the plane z = 0: the direction of the field.
def arrows(F, half, count=13, color=GRAY):
    step = 2 * half / (count - 1)
    points = np.array([[-half + i * step, -half + j * step, 0] for i in range(count) for j in range(count)])
    f = F(points)
    for p, v in zip(points, f):
        size = np.hypot(v[0], v[1])
        if not np.isfinite(size) or size == 0:
            continue
        a = 0.75 * step / size
        plt.quiver([p[0] - a * v[0] / 2], [p[1] - a * v[1] / 2], [a * v[0]], [a * v[1]], angles='xy', scale_units='xy', scale=1, color=color)

def field_line(F, x, y, half, color=BLUE, sense=1):
    xs, ys = em.FieldLines.Trace(F, x, y, half, sense * half / 150)
    plt.plot(xs, ys, color=color, linewidth=1.2)

def dot2(x, y, color=ORANGE):
    t = np.linspace(0, 2 * np.pi, 25)
    plt.fill(x + 0.07 * np.cos(t), y + 0.07 * np.sin(t), color=color)

def frame(half):
    plt.xlim(-half, half)
    plt.ylim(-half, half)
    plt.gca().set_aspect('equal')
```

## Compute

An electron.

```python
rest = ME * C0 ** 2 / QE
print(f'rest energy {rest / 1000:.1f} keV')
for beta in (0.01, 0.5, 0.99):
    p = em.Relativity.Momentum(ME, beta)
    kinetic, newton = p[0] * C0 / QE - rest, 0.5 * ME * beta ** 2 * C0 ** 2 / QE
    print(f'beta = {beta}: kinetic {kinetic / 1000:.3f} keV, Newton {newton / 1000:.3f} keV')
    check(abs((p[0] ** 2 - p[1] ** 2) / (ME * C0) ** 2 - 1) < 1e-9, 'invariant mass')
```

```text
rest energy 511.0 keV
beta = 0.01: kinetic 0.026 keV, Newton 0.026 keV
beta = 0.5: kinetic 79.052 keV, Newton 63.875 keV
beta = 0.99: kinetic 3111.377 keV, Newton 250.415 keV
```

Boost the momentum into the rest frame of the particle: only energy is left.

```python
at = em.Relativity.Boost(em.Relativity.Momentum(ME, 0.8), 0.8)
print(f'p_x in the rest frame {abs(at[1] / (ME * C0)):.6f} m c, energy / m c^2 = {at[0] / (ME * C0):.6f}')
```

```text
p_x in the rest frame 0.000000 m c, energy / m c^2 = 1.000000
```

### Answer

Momentum $\gamma mv$ and energy $\gamma mc^2$, parts of one four-vector. Newton is the first term of their expansion.

## Limits

A particle by itself. In collisions the total four-momentum is conserved, including that of the fields.

## Exercises

1. The energy of a photon with momentum $p$?
2. Why can nothing with mass reach $c$?

### Solutions

1. $pc$.
2. It would need infinite energy.

## Summary

- $(E/c,\vec p)$ transforms like $(ct,\vec r)$.
- $E^2=(pc)^2+(mc^2)^2$.
