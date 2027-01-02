# 9.3 Beyond the electric dipole

**Question.** If the dipole moment does not change, can a source still radiate?

**You need:** 9.2, 2.6. **You get:** the power of magnetic dipole and electric quadrupole radiation.

## The idea

The next terms of the expansion of the retarded potentials in (size of source)/(wavelength) are a **magnetic dipole** $m_0\cos\omega t$ and an **electric quadrupole** $Q_{ij}\cos\omega t$, with mean powers

$$\bar P_m=\frac{\mu_0 m_0^2\omega^4}{12\pi c^3}, \qquad \bar P_Q=\frac{\mu_0\,\omega^6}{1440\pi c^3}\sum_{ij}Q_{ij}^2 \tag{1}$$

Both are smaller than the electric dipole's by about $(v/c)^2$, where $v$ is the speed of the charges.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.MagneticDipolePower(m0, ω)` and `QuadrupolePower(Q, ω)` are (1); `RetardedLoopPotential` and `LienardWiechert` give the fields to check them with.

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

## A small loop

Formula (1) against the retarded potential of a loop of 1 cm with 2 A at 1 Grad/s. The pattern goes as $\sin^2\theta$, so the total power is $8\pi/3$ times $r^2S$ at 90°.

```python
loop = em.Curves.Circle(V(0, 0), 0.01)
w, r = 1e9, 100
period = 2 * np.pi / w
h, mean = period / 2000, 0.0
at = V(r, 0, 0)
for i in range(16):
    t = r / C0 + i * period / 16
    rate = (em.Radiation.RetardedLoopPotential(loop, 2.0, w, at, t + h) - em.Radiation.RetardedLoopPotential(loop, 2.0, w, at, t - h)) / (2 * h)
    mean += (rate[1] ** 2 + rate[2] ** 2) / (MU0 * C0) / 16
measured, formula = 8 * np.pi / 3 * mean * r * r, em.Radiation.MagneticDipolePower(2.0 * np.pi * 1e-4, w)
print(f'from the potential {measured:.4E} W')
print(f'formula            {formula:.4E} W')
check(abs(measured / formula - 1) < 2e-3, 'magnetic dipole')
```

```text
from the potential 4.8823E-04 W
formula            4.8840E-04 W
```

## Two charges in opposition

$+q$ at $\pm d\cos\omega t$ along $z$, with $-2q$ at rest: the dipole moment is always zero, and $Q_{zz}$ oscillates at $2\omega$. The pattern is $\sin^2\theta\cos^2\theta$, so the total is $32\pi/15$ times $r^2S$ at 45°.

```python
q, d = 1e-9, 0.01
om = 0.01 * C0 / d
far, T = 60 * C0 / om, np.pi / om
n = V(np.sin(np.pi / 4), 0, np.cos(np.pi / 4))
flux = 0.0
for i in range(16):
    t = far / C0 + i * T / 16
    e = V(0, 0)
    for side in (1, -1):
        e = e + em.Radiation.LienardWiechert(q, lambda s: V(0, 0, side * d * np.cos(om * s)), lambda s: V(0, 0, -side * d * om * np.sin(om * s)),
                                             lambda s: V(0, 0, -side * d * om * om * np.cos(om * s)), n * far, t)[0]
    across = e - n * np.dot(e, n)
    flux += np.dot(across, across) / (MU0 * C0) / 16
Q = [[-q * d * d, 0, 0], [0, -q * d * d, 0], [0, 0, 2 * q * d * d]]
seen, predicted = 32 * np.pi / 15 * flux * far * far, em.Radiation.QuadrupolePower(Q, 2 * om)
print(f'from the moving charges {seen:.3E} W')
print(f'formula                 {predicted:.3E} W')
check(abs(seen / predicted - 1) < 2e-2, 'quadrupole')
```

```text
from the moving charges 2.873E-08 W
formula                 2.874E-08 W
```

### Answer

Yes: through a changing magnetic moment or quadrupole. It is much weaker, and its power grows faster with frequency ($\omega^6$ for the quadrupole).

## Limits

The sources are small compared with the wavelength. A charge or a spherically symmetric pulsation radiates in no order.

## Exercises

1. By how much does the quadrupole power grow if $\omega$ doubles, at fixed size?
2. Two opposite dipoles side by side: which moment is left?

### Solutions

1. $2^6=64$ times.
2. The quadrupole.

## Summary

- Magnetic dipole and electric quadrupole are the next order in $v/c$.
- $\bar P_m\propto\omega^4$, $\bar P_Q\propto\omega^6$.
