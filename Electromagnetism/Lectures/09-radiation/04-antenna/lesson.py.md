# 9.4 The half-wave antenna

**Question.** Why do so many antennas measure half a wavelength, and what does a transmitter "see" at their terminals?

**You need:** 9.2. **You get:** the pattern and the radiation resistance, about 73 ohm.

## The idea

A wire half a wavelength long carries a standing current $I_0\cos kz$. Adding the fields of all its pieces, with their delays, gives the pattern

$$\frac{dP}{d\Omega}\propto\left[\frac{\cos\left(\frac\pi2\cos\theta\right)}{\sin\theta}\right]^2, \qquad P=\tfrac12R_{rad}I_0^2, \quad R_{rad}\approx73\ \Omega \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.HalfWavePattern`, `HalfWaveResistance` and `SolidAngleIntegral`.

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

The half-wave antenna is a little more directive than a short dipole.

```python
th = np.linspace(0, 2 * np.pi, 361)
pattern = np.array([em.Radiation.HalfWavePattern(a) for a in th])
plt.figure(figsize=(6, 6))
plt.plot(pattern * np.sin(th), pattern * np.cos(th), color=BLUE, linewidth=2, label='half wave')
plt.plot(np.sin(th) ** 3, np.sin(th) ** 2 * np.cos(th), color=ORANGE, linewidth=2, linestyle='--', label='short dipole')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Resistance, and the gain over an antenna radiating equally everywhere.

```python
resistance = em.Radiation.HalfWaveResistance()
h = np.pi / 2000
angles = (np.arange(2000) + 0.5) * h
integral = 2 * np.pi * sum(em.Radiation.HalfWavePattern(a) * np.sin(a) for a in angles) * h
gain = 4 * np.pi * em.Radiation.HalfWavePattern(np.pi / 2) / integral
print(f'radiation resistance {resistance:.2f} ohm, gain {gain:.3f}')
print(f'length at 100 MHz {em.Waves.Wavelength(100e6) / 2:.2f} m, current for 100 W {np.sqrt(200 / resistance):.2f} A')
check(abs(resistance - 73.1) < 0.1 and abs(gain - 1.64) < 0.01, 'half wave antenna')
```

```text
radiation resistance 73.08 ohm, gain 1.641
length at 100 MHz 1.50 m, current for 100 W 1.65 A
```

### Answer

At half a wavelength the antenna is resonant and looks like a resistance of about 73 Ω, which a 75 Ω cable feeds almost without reflection.

## Limits

A thin straight wire far from the ground, with an assumed sinusoidal current. The real length is a few per cent shorter.

## Exercises

1. A quarter-wave wire above a metal plane: resistance?
2. Why is a very short antenna inefficient?

### Solutions

1. About 36.5 Ω (an image completes it).
2. Its radiation resistance falls as $(l/\lambda)^2$, below the losses.

## Summary

- Pattern $[\cos(\tfrac\pi2\cos\theta)/\sin\theta]^2$.
- $R_{rad}\approx73\ \Omega$, gain 1.64.
