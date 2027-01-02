# 8.2 Plane waves: energy and polarisation

**Question.** How strong are the fields of sunlight, and what is polarisation?

**You need:** 7.7, 8.1. **You get:** the relations between E, B, intensity and polarisation.

## The idea

In a plane wave $\vec E$, $\vec B$ and the direction of travel $\hat k$ are mutually perpendicular, and

$$B = \frac Ec,\qquad\vec S = \frac{\vec E\times\vec B}{\mu_0},\qquad I = \langle S\rangle = \frac{\varepsilon_0cE_0^2}{2} \tag{1}$$

**Polarisation** is the path of the tip of $\vec E$ at a fixed point. With $E_y = a\cos\omega t$ and $E_z = b\cos(\omega t-\delta)$: a line if $\delta=0$, a circle if $\delta = 90°$ and $a=b$, otherwise an ellipse.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Intensity`, `Amplitude` and `RadiationPressure` are (1); `FieldEnergy.Poynting` and `Density` check them.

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

## The picture

The tip of $\vec E$ seen looking along the direction of travel.

```python
wt = np.linspace(0, 2 * np.pi, 181)
plt.figure(figsize=(10, 3.6))
for k, (delta, name) in enumerate(((0, 'linear'), (45, 'elliptic'), (90, 'circular'))):
    plt.subplot(1, 3, k + 1)
    plt.plot(np.cos(wt), np.cos(wt - delta * np.pi / 180), color=BLUE, linewidth=2)
    frame(1.2)
    plt.title(name)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Sunlight above the atmosphere: about 1361 W/m². Treated as one wave, the amplitudes, and the pressure $I/c$ on a black surface.

```python
I = 1361
E0 = em.Waves.Amplitude(I)
print(f'E0 = {E0:.0f} V/m, B0 = {E0 / C0 * 1e6:.2f} uT, pressure {em.Waves.RadiationPressure(I, False) * 1e6:.2f} uPa')
```

```text
E0 = 1013 V/m, B0 = 3.38 uT, pressure 4.54 uPa
```

## Check

The average of $|\vec S|$ over a period equals (1), and the electric and magnetic energies are equal.

```python
E, B = em.Fields.PlaneWave(E0, 1.0)
n = 1000
points = [(2 * np.pi * i / n, 0, 0) for i in range(n)]
mean = sum(em.FieldEnergy.Poynting(e, b)[0] for e, b in zip(E(np.array(points), 0), B(np.array(points), 0))) / n
print(f'mean S = {mean:.1f} W/m2')
print(f'u_E = {em.FieldEnergy.Density((0, E0, 0), (0, 0, 0)) * 1e6:.3f} uJ/m3, u_B = {em.FieldEnergy.Density((0, 0, 0), (0, 0, E0 / C0)) * 1e6:.3f} uJ/m3')
check(abs(mean - I) < 0.01, 'intensity')
```

```text
mean S = 1361.0 W/m2
u_E = 4.540 uJ/m3, u_B = 4.540 uJ/m3
```

### Answer

About 1 kV/m and 3.4 µT, with a pressure of a few micropascals: weak in force, large in power. Polarisation is how the direction of $\vec E$ moves in time; the intensity does not see it, a polariser does.

## Limits

Sunlight is not one wave: it is a mixture of frequencies and polarisations with random phases. The numbers are root mean equivalents.

## Exercises

1. How does $E_0$ change if the intensity falls to a quarter?
2. Why is the pressure on a mirror twice as large?

### Solutions

1. It halves.
2. The momentum of the wave is reversed, not just absorbed.

## Summary

- $\vec E\perp\vec B\perp\hat k$, $E=cB$.
- $I=\varepsilon_0cE_0^2/2$.
