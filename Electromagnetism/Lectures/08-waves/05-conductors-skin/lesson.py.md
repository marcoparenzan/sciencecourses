# 8.5 Waves in conductors: the skin depth

**Question.** How deep does a radio wave get into a metal, or into the sea?

**You need:** 8.2, 4.4. **You get:** attenuation, skin depth and why metals shine.

## The idea

In a conductor $\vec J=\sigma\vec E$ adds a damping term to the wave equation:

$$\nabla^2\vec E=\mu\varepsilon\,\partial_t^2\vec E+\mu\sigma\,\partial_t\vec E \tag{1}$$

The wave decays as $e^{-z/\delta}$. In a good conductor $\delta\simeq\sqrt{2/\mu\sigma\omega}$. Almost all the power is reflected.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.SkinDepth(f, σ, εr)` is exact for any $\sigma$; `Waves.ConductorReflectivity(f, σ)` is the reflected fraction at normal incidence.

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

```python
for f in (50, 1e6, 1e9):
    print(f'copper    {f:8.0E} Hz: delta = {em.Waves.SkinDepth(f, 5.96e7, 1.0) * 1000:.4f} mm, reflects {em.Waves.ConductorReflectivity(f, 5.96e7):.6f}')
for f in (100, 1e4, 1e9):
    print(f'sea water {f:8.0E} Hz: delta = {em.Waves.SkinDepth(f, 4.0, 80.0):.3f} m')
```

```text
copper       5E+01 Hz: delta = 9.2196 mm, reflects 1.000000
copper       1E+06 Hz: delta = 0.0652 mm, reflects 0.999997
copper       1E+09 Hz: delta = 0.0021 mm, reflects 0.999914
sea water    1E+02 Hz: delta = 25.165 m
sea water    1E+04 Hz: delta = 2.516 m
sea water    1E+09 Hz: delta = 0.013 m
```

## Check

The exact depth against $\sqrt{2/\mu_0\sigma\omega}$ in copper.

```python
w = 2 * np.pi * 1e6
approx, exact = np.sqrt(2 / (MU0 * 5.96e7 * w)), em.Waves.SkinDepth(1e6, 5.96e7, 1.0)
print(f'exact {exact * 1e6:.3f} um, good conductor formula {approx * 1e6:.3f} um')
check(abs(exact / approx - 1) < 1e-6, 'good conductor')
```

```text
exact 65.192 um, good conductor formula 65.192 um
```

### Answer

Micrometres into copper at radio frequencies, metres into the sea at kilohertz. Low frequencies go deeper: submarines listen on them.

## Limits

Ohm's law with a constant $\sigma$ holds up to the infrared. The same effect pushes alternating current to the surface of wires and raises their resistance.

## Exercises

1. By how much does the field fall after $3\delta$?
2. Why is a 1 mm copper box a good shield at 1 MHz?

### Solutions

1. To $e^{-3}\approx5\%$.
2. It is about 15 skin depths thick.

## Summary

- $\delta\simeq\sqrt{2/\mu\sigma\omega}$.
- Good conductors reflect almost everything.
