# 8.1 From the equations to waves

**Question.** Why do Maxwell's equations give waves, and how fast are they?

**You need:** 7.3. **You get:** the wave equation, and a simulation of it.

## The idea

For fields that depend only on $x$, with $\vec E = E_y\hat y$ and $\vec B = B_z\hat z$, the two curl equations read

$$\frac{\partial E_y}{\partial x} = -\frac{\partial B_z}{\partial t},\qquad\frac{\partial B_z}{\partial x} = -\mu_0\varepsilon_0\frac{\partial E_y}{\partial t} \tag{1}$$

Differentiate the first in $x$, use the second:

$$\frac{\partial^2E_y}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2E_y}{\partial t^2},\qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \tag{2}$$

Any shape $f(x-ct)$ solves it: it travels without changing. To simulate, (1) is stepped on two grids shifted by half a cell.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Yee(eps, courant, steps, centre, width)` is the simulation on the two grids; `Waves.Speed(mu, eps)` is $c$.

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

A pulse moving right, at three moments. Units with $c=1$, cells of size 1, half a cell of time per step.

```python
vacuum = np.ones(400)

def pulse(steps):
    return em.Waves.Yee(vacuum, 0.5, steps, 60.0, 12.0)[0]

plt.figure(figsize=(9, 4))
for k, color in enumerate((BLUE, ORANGE, GREEN)):
    plt.plot(np.arange(400), pulse(200 * k), color=color, linewidth=2, label=f'{200 * k} steps')
plt.xlabel('cell')
plt.ylabel('E')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The position of the peak gives the speed: cells travelled over time.

```python
start, end = np.argmax(pulse(0)), np.argmax(pulse(400))
print(f'peak from {start} to {end}: speed {(end - start) / (400 * 0.5):.3f} c')
```

```text
peak from 60 to 260: speed 1.000 c
```

## Check

The number behind $c$, in several types: $1/\sqrt{\mu_0\varepsilon_0}$.

```python
mu, eps = np.float32(MU0), np.float32(EPS0)
print(f'float32 c = {1 / np.sqrt(mu * eps):.0f} m/s')
print(f'float64 c = {em.Waves.Speed(MU0, EPS0):.0f} m/s')
check(abs(em.Waves.Speed(MU0, EPS0) - C0) < 1, 'speed of light')
```

```text
float32 c = 299792480 m/s
float64 c = 299792458 m/s
```

### Answer

A changing $\vec B$ makes a curling $\vec E$, a changing $\vec E$ a curling $\vec B$: the two feed each other and the disturbance moves on, at $1/\sqrt{\mu_0\varepsilon_0} = 299\,792\,458$ m/s. Light is this. The number has nine digits: a type that holds about seven, such as `float` or `Decimal32`, gets the last ones wrong.

## Limits

The grid is exact in one dimension only when $c\,dt = dx$; with $0.5$, as here, short wavelengths travel slightly slower than long ones (numerical dispersion).

## Exercises

1. What does $f(x+ct)$ describe?
2. What happens to the simulation if $c\,dt > dx$?

### Solutions

1. A wave moving towards $-x$.
2. It grows without bound: information cannot cross more than one cell per step.

## Summary

- The curl equations give the wave equation.
- $c=1/\sqrt{\mu_0\varepsilon_0}$.
