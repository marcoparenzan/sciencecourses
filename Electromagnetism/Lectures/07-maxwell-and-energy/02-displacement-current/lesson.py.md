# 7.2 Maxwell's term: the displacement current

**Question.** Ampère's law round the wire of a charging capacitor gives two answers. Which is right?

**You need:** 2.4, 5.3, 7.1. **You get:** the Ampère-Maxwell law.

## The idea

A loop round the wire can be spanned by a flat disc, crossed by the current $I$, or by a bag that passes **between the plates**, crossed by no current. Ampère's law cannot give both. Maxwell added a term:

$$\oint_C\vec B\cdot d\vec l = \mu_0 I + \mu_0\varepsilon_0\frac{d}{dt}\int_S\vec E\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

Between the plates $E=Q/\varepsilon_0A$, so $\varepsilon_0\,d(EA)/dt = dQ/dt = I$: the **displacement current** equals the current in the wire. Taking the divergence of the local form gives the continuity equation (7.1).

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.DisplacementCurrent(E, surface, t, dt)` is $\varepsilon_0\,d/dt\int\vec E\cdot d\vec A$.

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

Round plates of radius 10 cm charged with a current of 1 A: $B$ at the distance $r$ from the axis, between the plates.

```python
current, R = 1, 0.1
r = np.linspace(0.001, 0.3, 150)
wire = np.array([em.Magnetostatics.WireField(current, (s, 0, 0))[1] for s in r])
between = np.where(r < R, wire * (r / R) ** 2, wire)
plt.figure(figsize=(8, 4))
plt.plot(r * 100, between * 1e6, color=BLUE, linewidth=2, label='between the plates')
plt.plot(r * 100, wire * 1e6, color=ORANGE, linewidth=1.5, linestyle='--', label='round the wire')
plt.xlabel('distance from the axis (cm)')
plt.ylabel('B (uT)')
plt.ylim(0, 8)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The capacitor charges through a resistor: $Q(t)=Q_0(1-e^{-t/\tau})$, here $Q_0 = 1\,\mu$C and $\tau = 1\,\mu$s. The current in the wire and $\varepsilon_0 A\,dE/dt$ between the plates:

```python
q0, tau, A, dt = 1e-6, 1e-6, np.pi * R * R, 1e-10
plate = em.Surfaces.Disc((0, 0, 0), R)

def displacement_current(t):
    flux = [em.VectorCalculus.Flux(em.Fields.Uniform((0, 0, q0 * (1 - np.exp(-s / tau)) / (EPS0 * A))), plate, 200) for s in (t - dt, t + dt)]
    return EPS0 * (flux[1] - flux[0]) / (2 * dt)

for t in (0.5e-6, 1e-6, 2e-6):
    wire = q0 / tau * np.exp(-t / tau)
    displacement = displacement_current(t)
    print(f't = {t * 1e6:g} us: wire {wire:.4f} A, between the plates {displacement:.4f} A')
    check(abs(wire - displacement) < 1e-4, 'displacement current')
```

```text
t = 0.5 us: wire 0.6065 A, between the plates 0.6065 A
t = 1 us: wire 0.3679 A, between the plates 0.3679 A
t = 2 us: wire 0.1353 A, between the plates 0.1353 A
```

## Check

The two surfaces on the same loop of radius 15 cm: one crosses the wire, one crosses all the electric flux.

```python
now = 1e-6
disc = MU0 * q0 / tau * np.exp(-now / tau)
bag = MU0 * displacement_current(now)
print(f'mu0 I = {disc * 1e9:.2f} nT m, through the gap = {bag * 1e9:.2f} nT m')
check(abs(bag / disc - 1) < 1e-4, 'the two surfaces agree')
```

```text
mu0 I = 462.29 nT m, through the gap = 462.27 nT m
```

### Answer

Both, once the changing electric flux is counted: through the disc it is the current, through the bag the displacement current, and they are equal. "Ampère–Maxwell" and "Maxwell–Ampère" are this one law. A changing $\vec E$ makes $\vec B$ as a changing $\vec B$ makes $\vec E$, and that gives waves (part 8).

## Limits

The formulas ignore the fringing field at the edge of the plates. The displacement "current" moves no charge.

## Exercises

1. $B$ at the edge of the plates for 1 A?
2. At high frequency, does current "pass through" a capacitor?

### Solutions

1. $\mu_0/2\pi\cdot 0.1 = 2\ \mu$T.
2. No charge crosses the gap, but the displacement current carries the circuit on.

## Summary

- Ampère–Maxwell: currents and changing electric fields make $\vec B$.
- It is what makes charge conservation consistent.
