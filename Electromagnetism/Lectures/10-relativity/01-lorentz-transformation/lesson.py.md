# 10.1 The Lorentz transformation

**Question.** Maxwell's equations give light one speed. Seen from which frame?

**You need:** 8.2. **You get:** the transformation that keeps c the same for everybody.

## The idea

Every inertial frame finds the same laws and the same $c$. For a frame moving at $v=\beta c$ along $x$:

$$ct'=\gamma(ct-\beta x),\quad x'=\gamma(x-\beta ct),\quad \gamma=\frac1{\sqrt{1-\beta^2}} \tag{1}$$

The interval $(ct)^2-x^2-y^2-z^2$ is the same for all. Moving clocks run slow by $\gamma$, and velocities add as $(u+v)/(1+uv/c^2)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Gamma`, `Boost` on a `FourVector<T>` $(ct,x,y,z)$, and `AddVelocities`.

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

```python
for beta in (0.1, 0.6, 0.99):
    print(f'beta = {beta}: gamma = {em.Relativity.Gamma(beta):.4f}')
event1 = np.array([5.0, 3, 1, 0])
seen = em.Relativity.Boost(event1, 0.6)
print(f'event (5, 3, 1, 0) seen at 0.6 c: ({seen[0]:g}, {seen[1]:g}, {seen[2]:g}, {seen[3]:g})')
square = lambda a: a[0] ** 2 - np.sum(a[1:] ** 2)
print(f'interval {square(event1):.3f} and {square(seen):.3f}')
check(abs(square(event1) - square(seen)) < 1e-12, 'invariant interval')
```

```text
beta = 0.1: gamma = 1.0050
beta = 0.6: gamma = 1.2500
beta = 0.99: gamma = 7.0888
event (5, 3, 1, 0) seen at 0.6 c: (4, 0, 1, 0)
interval 15.000 and 15.000
```

## Light stays light

A flash seen from a fast frame, and two speeds added.

```python
light = em.Relativity.Boost((1, 1, 0, 0), 0.9)
print(f"x'/ct' = {light[1] / light[0]:.6f}")
print(f'0.9 c + 0.9 c = {em.Relativity.AddVelocities(0.9, 0.9):.5f} c, 0.5 c + c = {em.Relativity.AddVelocities(0.5, 1.0):.5f} c')
check(abs(light[1] / light[0] - 1) < 1e-12, 'speed of light')
```

```text
x'/ct' = 1.000000
0.9 c + 0.9 c = 0.99448 c, 0.5 c + c = 1.00000 c
```

### Answer

From every inertial frame. Space and time must then mix as in (1), and no sum of speeds goes beyond $c$.

## Limits

Frames without acceleration and no gravity. The everyday addition $u+v$ is the limit for $\beta\ll1$.

## Exercises

1. A muon at $\gamma=10$ lives $2.2\,\mu$s in its frame: how far does it go?
2. Are two events simultaneous in one frame simultaneous in all?

### Solutions

1. About 6.6 km.
2. No, unless they happen at the same $x$.

## Summary

- (1) keeps $c$ and the interval.
- Time dilation, length contraction, velocity addition.
