# 4.4 Ohm's law at a point

**Question.** Why is the current in a metal proportional to the field, and not ever increasing?

**You need:** 7.4. **You get:** the conductivity from a model of collisions.

## The idea

$$\vec J = \sigma\vec E \tag{1}$$

A **property of materials**, not a law of the fields. The Drude model: electrons accelerate in the field, collide after a mean time $\tau$ and start again with a random velocity. The average velocity they gain is $\vec v_d = q\vec E\tau/m$, so

$$\sigma = \frac{nq^2\tau}{m} \tag{2}$$

with $n$ electrons per m³. For a wire of length $l$ and section $A$, (1) becomes $V = RI$ with $R = l/\sigma A$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.Conductivity` is (2), `CollisionTime` its inverse, `DriftSpeed` and `Resistance` the last two quantities.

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

One electron, made-up units: it speeds up between collisions, and each collision resets it. Collision times are drawn from a fixed sequence, so both languages see the same ones.

```python
seed = 7
times, speeds = [0.0], [0.0]
now = 0.0
for i in range(25):
    seed = seed * 16807 % 2147483647
    free = -np.log(seed / 2147483647)
    now += free
    times += [now, now]
    speeds += [free, 0.0]
plt.figure(figsize=(9, 4.5))
plt.plot(times, speeds, color=BLUE, linewidth=1.5)
plt.plot([0, now], [1, 1], color=ORANGE, linewidth=2, linestyle='--', label='a tau')
plt.xlabel('time / tau')
plt.ylabel('velocity gained')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Looking at a random instant, the time since the last collision has mean $\tau$. Average over 100000 electrons, each with a thermal velocity a hundred times larger than the drift, which averages out.

```python
n = 100000
i = np.arange(n)
since = -np.log(1 - (i + 0.5) / n)          # time since the last collision, in tau
thermal = 2 * ((i * 0.6180339887498949) % 1) - 1
print(f'mean velocity {np.mean(thermal + 0.01 * since):.5f}, a tau = 0.01000')
```

```text
mean velocity 0.01000, a tau = 0.01000
```

## Check

Copper: $n = 8.5\times10^{28}$ m⁻³, $\sigma = 5.96\times10^7$ S/m. The collision time from (2), and the drift speed at 1 A in 1 mm².

```python
density, sigma = 8.5e28, 5.96e7
tau = em.Conduction.CollisionTime(sigma, density, QE, ME)
drift = em.Conduction.DriftSpeed(1.0 / 1e-6, density, QE)
print(f'tau = {tau:.2E} s, drift {drift * 1000:.3f} mm/s, 1 m of wire: {em.Conduction.Resistance(1.0, 1e-6, sigma) * 1000:.2f} mohm')
check(2e-14 < tau < 3e-14, 'tau about 25 fs')
```

```text
tau = 2.49E-14 s, drift 0.073 mm/s, 1 m of wire: 16.78 mohm
```

### Answer

Collisions take away what the field gives: on average an electron keeps the acceleration of one free time, $a\tau$, so the current is proportional to the field. The drift is less than a tenth of a millimetre per second; the signal is fast because the **field** travels along the wire, not the electrons.

## Limits

The model gives the right form, not the right $\tau$ or its temperature dependence, which need quantum theory. Diodes, gases and superconductors do not obey (1).

## Exercises

1. Resistance of 10 m of copper, 2.5 mm²?
2. What happens to $\sigma$ if collisions become twice as frequent?

### Solutions

1. $10/(5.96\times10^7\cdot 2.5\times10^{-6}) \approx 67$ mΩ.
2. It halves.

## Summary

- $\vec J=\sigma\vec E$ is a material property.
- $\sigma = nq^2\tau/m$; drift speeds are tiny.
