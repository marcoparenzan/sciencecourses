# 6.6 Generators and motors

**Question.** A coil turning in a field makes electricity; fed with electricity it turns. Why is it the same machine?

**You need:** 6.1, 6.2. **You get:** the emf of a generator, the back emf of a motor and the turning field.

## The idea

A coil of $N$ turns turning at $\omega$ has the flux $NBA\cos\omega t$, so

$$\mathcal E=NBA\,\omega\sin\omega t \tag{1}$$

A direct current motor with constant $k$ gives the torque $\tau=kI$ and, turning, the **back emf** $k\omega$:

$$V=IR+k\omega \tag{2}$$

The same $k$ appears in both, which is what keeps the power balanced: $VI=I^2R+\tau\omega$. Three coils 120° apart, fed 120° apart, make a field of constant size that turns: the heart of the alternating current motor.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Machines.GeneratorEmf`, `DiscEmf`, `MotorCurrent`, `MotorTorque`, `MotorSpeed` and `ThreePhaseField`; `Induction.Emf` differentiates any flux.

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

## The generator

Formula (1) against the derivative of the flux through a loop that really turns.

```python
B, a, b, w = 0.3, 0.2, 0.1, 2 * np.pi * 50
potential = em.Fields.Linear(V(0, -B / 2), V(B / 2, 0), V(0, 0))       # curl of this is B along z

def flux(t):
    return em.VectorCalculus.LineIntegral(potential, em.Loops.Rectangle(a, b, w * t))

instant = 0.003
print(f'-N dPhi/dt = {em.Induction.Emf(flux, instant, 1e-6, 20):.3f} V')
print(f'N B A w sin wt = {em.Machines.GeneratorEmf(20, B, a * b, w, instant):.3f} V')
check(abs(em.Induction.Emf(flux, instant, 1e-6, 20) / em.Machines.GeneratorEmf(20, B, a * b, w, instant) - 1) < 1e-5, 'generator')
```

```text
-N dPhi/dt = 30.499 V
N B A w sin wt = 30.499 V
```

## The motor

A small motor with example values: 24 V, 0.8 Ω, $k$ = 0.05 V s.

```python
volts, ohms, k = 24, 0.8, 0.05
for load in (0.0, 0.2, 0.5):
    speed = em.Machines.MotorSpeed(volts, ohms, k, load)
    current = em.Machines.MotorCurrent(volts, ohms, k, speed)
    print(f'load {load:.1f} N m: {speed * 60 / (2 * np.pi):.0f} rpm, {current:.1f} A, efficiency {(load * speed) / (volts * max(current, 1e-12)):.0%}')
print(f'stalled: {em.Machines.MotorCurrent(volts, ohms, k, 0):.0f} A, {em.Machines.MotorTorque(k, em.Machines.MotorCurrent(volts, ohms, k, 0)):.1f} N m')
```

```text
load 0.0 N m: 4584 rpm, 0.0 A, efficiency 0%
load 0.2 N m: 3973 rpm, 4.0 A, efficiency 87%
load 0.5 N m: 3056 rpm, 10.0 A, efficiency 67%
stalled: 30 A, 1.5 N m
```

## The turning field

The components of the sum of the three coils over one period of 50 Hz.

```python
ms = np.linspace(0, 20, 300)
field = np.array([em.Machines.ThreePhaseField(1.0, w, t / 1000) for t in ms])
plt.figure(figsize=(8, 4))
plt.plot(ms, field[:, 0], color=BLUE, linewidth=2, label='B_x')
plt.plot(ms, field[:, 1], color=ORANGE, linewidth=2, label='B_y')
plt.plot(ms, norm(field), color=GREEN, linewidth=2, label='|B|')
plt.xlabel('t (ms)')
plt.ylabel('field (in units of one coil)')
plt.legend(loc='lower left')
plt.show()
check(np.all(np.abs(norm(field) - 1.5) < 1e-9), 'constant size 3/2')
```

![Figure 1](lesson.py_images/cell-010-1.png)

### Answer

The force on moving charges does both. A motor generates a back emf while it turns; drive it faster than $V/k$ and the current reverses: it charges the supply.

## Limits

Friction, iron losses, saturation and the inductance of the windings are left out. The no load speed and the stall current are the two ends of an ideal straight line.

## Exercises

1. Why does a motor draw a large current when it starts?
2. What is the emf of Faraday's disc of radius 0.2 m at 40 rad/s in 0.5 T?

### Solutions

1. It is not turning yet, so there is no back emf: $I=V/R$.
2. $B\omega R^2/2=0.4$ V.

## Summary

- Generator: $\mathcal E=NBA\omega\sin\omega t$.
- Motor: $V=IR+k\omega$, $\tau=kI$.
- Three phases make a turning field.
