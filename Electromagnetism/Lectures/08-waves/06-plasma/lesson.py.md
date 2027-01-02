# 8.6 Waves in a plasma

**Question.** Why do some radio waves bounce off the upper atmosphere while others go through to satellites?

**You need:** 8.2. **You get:** the plasma frequency and dispersion.

## The idea

Free electrons with no collisions follow the field. Their current changes the dispersion relation to

$$\omega^2=\omega_p^2+c^2k^2, \qquad \omega_p=\sqrt{\frac{ne^2}{\varepsilon_0m}} \tag{1}$$

Below the **plasma frequency** $\omega_p$ there is no travelling wave: total reflection. Above it the phase speed exceeds $c$ and the group speed, which carries the signal, is below $c$, with $v_pv_g=c^2$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.PlasmaFrequency(n)` and `Waves.PlasmaSpeeds(ω, ωp)`.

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

A daytime ionosphere with an electron density of $10^{12}$ m⁻³ (a typical value).

```python
wp = em.Waves.PlasmaFrequency(1e12)
print(f'plasma frequency {wp / (2 * np.pi) / 1e6:.2f} MHz')
for f in (10e6, 30e6, 1.5e9):
    phase, group = em.Waves.PlasmaSpeeds(2 * np.pi * f, wp)
    print(f'{f / 1e6:6g} MHz: phase {phase / C0:.5f} c, group {group / C0:.5f} c')
    check(abs(phase * group / C0 ** 2 - 1) < 1e-12, 'vp vg = c^2')
```

```text
plasma frequency 8.98 MHz
    10 MHz: phase 2.27134 c, group 0.44027 c
    30 MHz: phase 1.04804 c, group 0.95416 c
  1500 MHz: phase 1.00002 c, group 0.99998 c
```

## The picture

```python
ratio = np.linspace(1.001, 3, 200)
speeds = [em.Waves.PlasmaSpeeds(x * wp, wp) for x in ratio]
plt.figure(figsize=(8, 4))
plt.plot(ratio, [s[0] / C0 for s in speeds], color=BLUE, linewidth=2, label='phase')
plt.plot(ratio, [s[1] / C0 for s in speeds], color=ORANGE, linewidth=2, label='group')
plt.xlabel('omega / omega_p')
plt.ylabel('speed / c')
plt.ylim(0, 4)
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-008-1.png)

### Answer

Below about 9 MHz the ionosphere is a mirror, so short waves can follow the curve of the Earth; satellite links use much higher frequencies and pass, slightly delayed.

## Limits

No collisions and no magnetic field: the real ionosphere has both, and layers of different density. Oblique paths reflect at higher frequencies.

## Exercises

1. Why does a metal reflect visible light but transmit ultraviolet?
2. The delay of a GPS signal depends on frequency: what use is that?

### Solutions

1. Its plasma frequency is in the ultraviolet.
2. With two frequencies the delay can be measured and removed.

## Summary

- $\omega^2=\omega_p^2+c^2k^2$.
- Reflection below $\omega_p$; $v_pv_g=c^2$ above.
