# 7.4 The Lorentz force

**Question.** What do the fields do to a moving charge?

**You need:** 1.1, 2.1. **You get:** the force law, and an integrator that keeps the energy.

## The idea

$$\vec F = q\,(\vec E + \vec v\times\vec B) \tag{1}$$

The magnetic part is perpendicular to the velocity: it **turns** the path and does no work. In a uniform $\vec B$, with $\vec v$ across it, the path is a circle:

$$r = \frac{mv}{|q|B},\qquad T = \frac{2\pi m}{|q|B} \tag{2}$$

The period does not depend on the speed. To follow a charge numerically, the **Boris** method rotates the velocity instead of pushing it, so the speed stays exact.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`ChargeDynamics.LorentzForce` is (1); `ChargeDynamics.Boris` and `Orbit` follow a charge; `CyclotronRadius` and `CyclotronFrequency` are (2).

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

Units with $q/m = 1$, $B = 1$ out of the page, speed 1: a circle of radius 1. Two methods with 40 steps per turn, five turns.

```python
h = 2 * np.pi / 40

def euler(turns):
    r, v = V(0, 1), V(1, 0)
    xs, ys = [0.0], [1.0]
    for i in range(turns * 40):
        v = v + h * em.ChargeDynamics.LorentzForce(1.0, (0, 0, 0), v, (0, 0, 1))          # push along the force
        r = r + h * v
        xs.append(r[0])
        ys.append(r[1])
    return np.array(xs), np.array(ys), norm(v)

good = em.ChargeDynamics.Orbit((0, 1, 0), (1, 0, 0), (0, 0, 0), (0, 0, 1), 1.0, h, 200)
bad = euler(2)
plt.figure(figsize=(6, 6))
plt.plot(bad[0], bad[1], color=ORANGE, linewidth=1.5, label='Euler, 2 turns')
plt.plot(good[0], good[1], color=BLUE, linewidth=2, label='Boris, 5 turns')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A proton at $10^6$ m/s in 0.1 T.

```python
B, speed = 0.1, 1e6
frequency = em.ChargeDynamics.CyclotronFrequency(QE, B, MP)
print(f'radius {em.ChargeDynamics.CyclotronRadius(MP, speed, QE, B) * 100:.2f} cm, period {1 / frequency * 1e9:.1f} ns, frequency {frequency / 1e6:.3f} MHz')
```

```text
radius 10.44 cm, period 655.9 ns, frequency 1.525 MHz
```

## Check

The speed after five turns: Boris keeps it in every number type, Euler does not.

```python
print(f'Boris: {norm(good[2]):.4f}')
print(f'Euler: {euler(5)[2]:.4f}')
check(abs(norm(good[2]) - 1) < 1e-12, 'Boris keeps the speed')
```

```text
Boris: 1.0000
Euler: 11.4438
```

### Answer

The electric field pushes along itself; the magnetic field pushes across the velocity and only turns it. That is why cyclotrons work with a fixed frequency, and why a plain Euler step, which pushes along the tangent and drifts outwards, invents energy.

## Limits

(2) holds far below the speed of light. An accelerating charge radiates and loses energy, ignored here.

## Exercises

1. Work done by a magnetic field in one turn?
2. How does the radius change if the speed doubles?

### Solutions

1. Zero.
2. It doubles; the period does not change.

## Summary

- $\vec F=q(\vec E+\vec v\times\vec B)$.
- Circle of radius $mv/qB$; Boris keeps the speed.
