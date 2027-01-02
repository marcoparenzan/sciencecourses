# 9.6 Radiation reaction

**Question.** A radiating charge loses energy. Which force takes it away?

**You need:** 9.5. **You get:** the Abraham–Lorentz force, its trouble, and the natural width of a line.

## The idea

Balancing Larmor's power over a periodic motion asks for a force proportional to the **jerk**, Abraham and Lorentz:

$$\vec F_{rad}=\frac{q^2}{6\pi\varepsilon_0c^3}\,\dot{\vec a}=m\tau\,\dot{\vec a}, \qquad \tau=\frac{q^2}{6\pi\varepsilon_0mc^3} \tag{1}$$

Taken literally (1) has solutions that accelerate by themselves. Since $\tau$ is tiny, the jerk is taken from the other forces instead (Landau and Lifshitz): in a magnetic field $\vec a=\vec a_0+\tau\tfrac{q}{m}\,\vec a_0\times\vec B$. A bound electron then rings down with the width $\Gamma=\tau\omega_0^2$. At any speed the power is Liénard's.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`RadiationReaction` has `Time`, `AbrahamLorentz`, `Push` (the reduced equation in a magnetic field), `Lienard`, `DampingRate` and `ResonantCrossSection`.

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

## The numbers

```python
tau = em.RadiationReaction.Time(QE, ME)
print(f'tau of the electron = {tau:.3E} s')
atom = 2 * np.pi * C0 / 500e-9
width = em.RadiationReaction.DampingRate(QE, ME, atom)
print(f'a line at 500 nm: lifetime {1 / width * 1e9:.1f} ns, Q = {atom / width:.2E}')
print(f'in 1 T an electron slows by e in {1 / (tau * (QE / ME) ** 2):.1f} s')
```

```text
tau of the electron = 6.266E-24 s
a line at 500 nm: lifetime 11.2 ns, Q = 4.24E+07
in 1 T an electron slows by e in 5.2 s
```

## A spiral

In units with $q=m=1$ and $\tau$ enlarged to make it visible: the circle winds inwards, and the speed falls as $e^{-\tau\omega^2t}$.

```python
field = V(0, 0, 10)
position, velocity = V(0, 0.1), V(1, 0)
enlarged, dt = 2e-3, 1e-2
xs, ys = [position[0]], [position[1]]
for i in range(600):
    position, velocity = em.RadiationReaction.Push(position, velocity, field, 1.0, enlarged, dt)
    xs.append(position[0])
    ys.append(position[1])
plt.figure(figsize=(5, 5))
plt.plot(xs, ys, color=BLUE, linewidth=1)
plt.axis('equal')
plt.show()
print(f'speed after 6 s {norm(velocity):.5f}, expected {np.exp(-enlarged * 100 * 6):.5f}')
check(abs(norm(velocity) - np.exp(-enlarged * 100 * 6)) < 1e-3, 'exponential decay')
```

![Figure 1](lesson.py_images/cell-008-1.png)

```text
speed after 6 s 0.30119, expected 0.30119
```

## The energy balance

Over a period of $x=a\sin\omega t$ the work of (1) is minus the energy Larmor sends out.

```python
q, a, om = 1e-9, 0.1, 2e6
period, work, radiated = 2 * np.pi / om, 0.0, 0.0
for i in range(200):
    t = (i + 0.5) * period / 200
    jerk = V(-a * om ** 3 * np.cos(om * t), 0)
    work += em.RadiationReaction.AbrahamLorentz(q, jerk)[0] * a * om * np.cos(om * t) * period / 200
    radiated += em.Radiation.Larmor(q, -a * om * om * np.sin(om * t)) * period / 200
print(f'work of the reaction {work:.6E} J')
print(f'radiated             {radiated:.6E} J')
check(abs(work + radiated) < 1e-9 * radiated, 'energy balance')
```

```text
work of the reaction -5.588920E-17 J
radiated             5.588920E-17 J
```

### Answer

The radiation reaction (1), the recoil of the charge's own field. It is very small: it matters for the width of atomic lines and for electrons in strong fields.

## Limits

Classical theory stops well before the times $\tau$: below the Compton wavelength quantum electrodynamics takes over. The runaway solutions of (1) are a sign of it.

## Exercises

1. Why is there no reaction force on a uniformly accelerated charge in (1)?
2. How does the lifetime of a line depend on its wavelength?

### Solutions

1. Its jerk is zero, although it radiates: the balance holds over periodic motions, not instant by instant.
2. As $\lambda^2$.

## Summary

- $\vec F_{rad}=m\tau\dot{\vec a}$, with $\tau\approx6\times10^{-24}$ s for the electron.
- Use it as a small correction (Landau–Lifshitz).
- $\Gamma=\tau\omega_0^2$ is the natural width.
