# 5.11 Ferromagnetism: a field that remembers

**Question.** How can iron stay magnetised with no current at all?

**You need:** 5.10. **You get:** Weiss's model, the Curie temperature and hysteresis.

## The idea

Weiss: each atomic dipole feels the applied field **plus a field made by the others**, proportional to the magnetisation. For two orientations, in reduced units,

$$m=\tanh\frac{m+h}{t}, \qquad t=\frac{T}{T_C} \tag{1}$$

For $t<1$ there is a solution with $m\ne0$ even at $h=0$: spontaneous magnetisation. Which one is found depends on the history.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMatter.Weiss(h, t, start)` solves (1) by iteration from a starting magnetisation.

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

## Spontaneous magnetisation

```python
t = np.linspace(0.05, 1.3, 126)
plt.figure(figsize=(8, 4))
plt.plot(t, [em.MagneticMatter.Weiss(0.0, s, 1.0, 3000) for s in t], color=BLUE, linewidth=2)
plt.xlabel('T / Tc')
plt.ylabel('m at h = 0')
plt.show()
check(em.MagneticMatter.Weiss(0.0, 0.5, 1.0) > 0.9 and em.MagneticMatter.Weiss(0.0, 1.2, 1.0) < 1e-6, 'Curie temperature')
```

![Figure 1](lesson.py_images/cell-006-1.png)

## The hysteresis loop

Change $h$ up and down, starting each step from the last magnetisation.

```python
up = np.linspace(-0.6, 0.6, 121)
down = up[::-1]
m = -1.0

def sweep(values):
    global m
    result = []
    for h in values:
        m = em.MagneticMatter.Weiss(h, 0.6, m)
        result.append(m)
    return result

rising = sweep(up)
falling = sweep(down)
plt.figure(figsize=(8, 5))
plt.plot(up, rising, color=BLUE, linewidth=2, label='h rising')
plt.plot(down, falling, color=ORANGE, linewidth=2, label='h falling')
plt.xlabel('h')
plt.ylabel('m')
plt.legend(loc='lower right')
plt.show()
print(f'at h = 0: rising {rising[60]:.3f}, falling {falling[60]:.3f}')
```

![Figure 2](lesson.py_images/cell-008-1.png)

```text
at h = 0: rising -0.907, falling 0.907
```

### Answer

The dipoles hold each other in line. Below the Curie temperature two opposite states are stable, and only a reverse field strong enough flips one into the other.

## Limits

A mean field model: real iron splits into domains, and its loop is set by how domain walls move. The force between dipoles is quantum mechanical, not magnetic.

## Exercises

1. What is the area of the loop?
2. Which material for a transformer: wide or narrow loop?

### Solutions

1. Proportional to the energy lost in each cycle.
2. Narrow.

## Summary

- A field from the neighbours gives spontaneous magnetisation below $T_C$.
- The state depends on the history: hysteresis.
