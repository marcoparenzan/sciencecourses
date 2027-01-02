# 7.7 Poynting's theorem: where energy flows

**Question.** A resistor heats up. By which road does the energy arrive?

**You need:** 1.3, 4.4, 7.6. **You get:** the Poynting vector and the energy balance.

## The idea

From Maxwell's equations follows a conservation law for energy:

$$\frac{d}{dt}\int_V u\,dV + \oint_{\partial V}\vec S\cdot d\vec A = -\int_V\vec J\cdot\vec E\,dV,\qquad\vec S=\frac{\vec E\times\vec B}{\mu_0} \tag{1}$$

$\vec S$, the **Poynting vector**, is the power crossing a unit area. $\vec J\cdot\vec E$ is the power the fields give to the charges.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.Poynting(E, B)` is $\vec S$; its flux through `Surfaces.CylinderSide` is the power crossing the surface of the wire.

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

A resistive wire of radius 1 mm, seen end on. $E$ runs along the wire, towards you; $B$ circles it. $\vec S$ points **inwards**.

```python
a, length, current, volts = 1e-3, 1, 2, 3

def S(p):
    b = em.Magnetostatics.WireField(current, p)
    r2 = p[0] ** 2 + p[1] ** 2
    if r2 < a * a:
        b = b * (r2 / (a * a))
    return em.FieldEnergy.Poynting((0, 0, volts / length), b)

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
for i in range(12):
    for j in range(12):
        x, y = -3 + i * 6 / 11, -3 + j * 6 / 11
        f = S(V(0.001 * x, 0.001 * y))
        s = 0.75 * 6 / 11 / np.hypot(f[0], f[1])
        plt.quiver([x - s * f[0] / 2], [y - s * f[1] / 2], [s * f[0]], [s * f[1]], angles='xy', scale_units='xy', scale=1, color=ORANGE)
plt.plot(np.cos(t), np.sin(t), color=BLUE, linewidth=2)
frame(3)
plt.xlabel('mm')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The flux of $\vec S$ through the side of the wire, outward positive.

```python
# By symmetry S is radial and the same all round: flux = S_r times the area of the side.
through = S(V(a, 0))[0] * 2 * np.pi * a * length
print(f'power through the surface {through:.2f} W, V I = {volts * current:.2f} W')
```

```text
power through the surface -6.00 W, V I = 6.00 W
```

## Check

Steady state, so the stored energy is constant and (1) says: inflow equals the Joule heat $\int\vec J\cdot\vec E\,dV$.

```python
joule = current / (np.pi * a * a) * (volts / length) * np.pi * a * a * length
print(f'Joule heat {joule:.2f} W')
check(abs(-through - joule) < 0.01, 'Poynting')
```

```text
Joule heat 6.00 W
```

### Answer

It enters **from the side**, through the space around the wire: the flux of $\vec E\times\vec B/\mu_0$ into the surface is exactly $VI$. The source fills the space with fields, the wires guide them, and the energy flows where both fields are.

## Limits

Only the flux through a closed surface has an undisputed meaning; $\vec S$ at a point is the usual, not the only possible, choice.

## Exercises

1. Where does the energy flow in a coaxial cable?
2. $\vec S$ for $E$ and $B$ parallel?

### Solutions

1. In the insulator between the conductors, along the cable.
2. Zero.

## Summary

- $\vec S=\vec E\times\vec B/\mu_0$ is the power per unit area.
- Circuit power $VI$ travels in the fields.
