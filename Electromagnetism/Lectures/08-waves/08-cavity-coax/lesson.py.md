# 8.8 Cavities and lines

**Question.** What happens to waves in a closed metal box, or on a cable with a load at the end?

**You need:** 8.7, 8.9. **You get:** resonant frequencies and the reflection coefficient.

## The idea

A box $a\times b\times d$ holds standing waves only at

$$f_{mnp}=\frac c2\sqrt{\left(\frac ma\right)^2+\left(\frac nb\right)^2+\left(\frac pd\right)^2} \tag{1}$$

A coaxial line, with two conductors, carries a TEM wave at every frequency with impedance $Z_0=\sqrt{L'/C'}$. A load $Z_L$ reflects the fraction $\Gamma=\dfrac{Z_L-Z_0}{Z_L+Z_0}$ of the amplitude.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waveguides.CavityFrequency`, `Impedance` and `Reflection`; `Capacitance.Coaxial` and `Induction.CoaxialInductance`.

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

## The cavity

A microwave oven, 30 × 30 × 25 cm (invented round sizes): the modes near its 2.45 GHz.

```python
modes = []
for m in range(7):
    for n in range(7):
        for p in range(7):
            f = em.Waveguides.CavityFrequency(m, n, p, 0.3, 0.3, 0.25)
            if (m > 0) + (n > 0) + (p > 0) >= 2 and abs(f - 2.45e9) < 0.1e9:
                modes.append((f, f'({m},{n},{p})'))
for f, name in sorted(modes):
    print(f'{name}: {f / 1e9:.3f} GHz')
```

```text
(1,4,2): 2.384 GHz
(4,1,2): 2.384 GHz
(1,3,3): 2.394 GHz
(3,1,3): 2.394 GHz
(3,3,2): 2.436 GHz
(0,1,4): 2.450 GHz
(1,0,4): 2.450 GHz
(3,4,0): 2.498 GHz
(4,3,0): 2.498 GHz
(1,1,4): 2.500 GHz
(2,4,2): 2.536 GHz
(4,2,2): 2.536 GHz
(2,3,3): 2.546 GHz
(3,2,3): 2.546 GHz
(1,5,0): 2.548 GHz
(5,1,0): 2.548 GHz
```

## The line

A cable with $b/a=3.5$ in air and different loads.

```python
z0 = em.Waveguides.Impedance(em.Induction.CoaxialInductance(1.0, 3.5), em.Capacitance.Coaxial(1.0, 3.5))
print(f'Z0 = {z0:.1f} ohm')
for load in (0, 50, z0, 300, 1e12):
    g = em.Waveguides.Reflection(load, z0)
    print(f'load {load:8.4g} ohm: reflected amplitude {g:.3f}, power {g * g:.3f}')
```

```text
Z0 = 75.1 ohm
load        0 ohm: reflected amplitude -1.000, power 1.000
load       50 ohm: reflected amplitude -0.201, power 0.040
load    75.11 ohm: reflected amplitude 0.000, power 0.000
load      300 ohm: reflected amplitude 0.600, power 0.359
load    1e+12 ohm: reflected amplitude 1.000, power 1.000
```

### Answer

A box resonates at a discrete set of frequencies; a line reflects whatever its load does not match. A matched load takes everything.

## Limits

Lossless walls and conductors: real resonances have a width, given by the quality factor. The standing pattern is why an oven turns the food.

## Exercises

1. The lowest resonance of a cube of side 1 m?
2. What does a shorted line look like a quarter wavelength from the end?

### Solutions

1. $c\sqrt2/2=212$ MHz.
2. An open circuit.

## Summary

- A cavity: discrete $f_{mnp}$.
- A line: $Z_0$ and $\Gamma=(Z_L-Z_0)/(Z_L+Z_0)$.
