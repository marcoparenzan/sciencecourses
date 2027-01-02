# 9.5 Larmor, scattering and the atom that should collapse

**Question.** How much does any accelerating charge radiate?

**You need:** 9.1. **You get:** Larmor's formula, Thomson scattering and a classical paradox.

## The idea

A slowly moving charge with acceleration $a$ radiates

$$P=\frac{q^2a^2}{6\pi\varepsilon_0c^3} \tag{1}$$

An electron shaken by a light wave re-emits with the **Thomson cross section** $\sigma_T=\tfrac{8\pi}{3}r_e^2$, $r_e=e^2/4\pi\varepsilon_0mc^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.Larmor(q, a)` and `Radiation.ThomsonCrossSection()`.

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

A wave of intensity 1361 W/m² shakes a free electron: the scattered power from (1) with $a=eE/m$ (mean square).

```python
I = 1361
a = QE * em.Waves.Amplitude(I) / ME / np.sqrt(2)
scattered, sigma_t = em.Radiation.Larmor(QE, a), em.Radiation.ThomsonCrossSection()
print(f'scattered {scattered:.3E} W, sigma = {scattered / I:.3E} m2, Thomson {sigma_t:.3E} m2')
check(abs(scattered / I / sigma_t - 1) < 1e-6, 'Thomson')
```

```text
scattered 9.054E-26 W, sigma = 6.652E-29 m2, Thomson 6.652E-29 m2
```

## The paradox

An electron circling a proton accelerates, so it should radiate and spiral in. The time, from the Bohr radius: $t=a_0^3/4r_e^2c$. A rough check: energy over power at the start.

```python
a0, re = 5.29e-11, K * QE * QE / (ME * C0 ** 2)
acceleration = K * QE * QE / (ME * a0 ** 2)
power, energy = em.Radiation.Larmor(QE, acceleration), K * QE * QE / (2 * a0)
print(f'radiated power {power:.2E} W, binding energy {energy:.2E} J')
print(f'collapse time {a0 ** 3 / (4 * re * re * C0):.2E} s')
```

```text
radiated power 4.68E-08 W, binding energy 2.18E-18 J
collapse time 1.55E-11 s
```

### Answer

$P=q^2a^2/6\pi\varepsilon_0c^3$. Classically every atom would collapse in about $10^{-11}$ s: atoms exist, so this theory cannot be the whole story.

## Limits

Speeds much below $c$; at high speed the power grows as $\gamma^4$ or $\gamma^6$ (synchrotron radiation). Atoms need quantum mechanics.

## Exercises

1. Why do protons radiate far less than electrons for the same force?
2. What is $\sigma_T$ for a proton?

### Solutions

1. Their acceleration is about 1836 times smaller.
2. Smaller by $1836^2$.

## Summary

- Larmor: $P\propto q^2a^2$.
- Classical atoms are unstable: a limit of the theory.
