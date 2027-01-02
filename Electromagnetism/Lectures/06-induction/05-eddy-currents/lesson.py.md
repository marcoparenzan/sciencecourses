# 6.5 Eddy currents: the falling magnet

**Question.** A magnet dropped down a copper pipe falls very slowly, although copper is not magnetic. Why?

**You need:** 6.1, 5.7. **You get:** Lenz's law at work and the terminal speed.

## The idea

The moving magnet changes the flux through every ring of the pipe. The induced currents oppose the change (**Lenz**): they push the magnet back. The drag grows with the speed, so the magnet soon reaches a constant speed at which all the lost height becomes heat. For a dipole in a thin tube of radius $a$, thickness $w$:

$$v=\frac{1024\,Mg\,a^4}{45\,\mu_0^2m^2\sigma w} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.FallingMagnetSpeed(mass, g, m, a, w, σ)` is (1); `Induction.DipoleFlux` is the flux through one ring.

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

A 10 g magnet of moment 1 A m² in a copper tube of radius 8 mm and wall 1 mm.

```python
mass, g, m, a, w, sigma = 0.01, 9.81, 1.0, 8e-3, 1e-3, 5.96e7
v = em.Induction.FallingMagnetSpeed(mass, g, m, a, w, sigma)
print(f'terminal speed {v * 100:.1f} cm/s; one metre takes {1 / v:.1f} s instead of {np.sqrt(2 / g):.2f} s')
```

```text
terminal speed 9.7 cm/s; one metre takes 10.3 s instead of 0.45 s
```

## Check

Add the Joule heat of all the rings. The emf in a ring at height $z$ is $v\,d\Phi/dz$, its resistance $2\pi a/\sigma w\,dz$. The total power must equal $Mgv$.

```python
h = 1e-5
z = -0.2 + h / 2 + h * np.arange(40000)
dt = 1e-6
emf = -(em.Induction.DipoleFlux(m, a, z + v * dt) - em.Induction.DipoleFlux(m, a, z - v * dt)) / (2 * dt)
power = np.sum(emf ** 2 / (2 * np.pi * a / (sigma * w * h)))
print(f'heat {power * 1000:.3f} mW, gravity {mass * g * v * 1000:.3f} mW')
check(abs(power / (mass * g * v) - 1) < 1e-3, 'energy balance')
```

```text
heat 9.531 mW, gravity 9.531 mW
```

### Answer

The changing flux drives currents in the pipe whose field brakes the magnet. No contact and no magnetism of the copper are needed, only its conductivity.

## Limits

A point dipole, a thin wall, a slow fall (the currents' own inductance is neglected). The same currents waste energy in transformer cores, which are therefore laminated.

## Exercises

1. What if the tube is slit along its length?
2. How does $v$ depend on $\sigma$?

### Solutions

1. The rings are broken: almost no braking.
2. As $1/\sigma$.

## Summary

- Induced currents oppose their cause.
- At terminal speed gravity's power is Joule heat.
