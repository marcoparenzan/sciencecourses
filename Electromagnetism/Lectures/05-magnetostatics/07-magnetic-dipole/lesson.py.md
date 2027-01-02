# 5.7 The magnetic dipole

**Question.** What does a small current loop look like from far away?

**You need:** 5.5, 2.6. **You get:** the magnetic moment and the dipole field.

## The idea

There is no magnetic monopole term. The leading one is the **dipole**, with moment $\vec m=\tfrac I2\oint\vec r\times d\vec l$ (current times area):

$$\vec A=\frac{\mu_0}{4\pi}\frac{\vec m\times\vec r}{r^3}, \qquad \vec B=\frac{\mu_0}{4\pi r^3}\,\big(3(\vec m\cdot\hat r)\hat r-\vec m\big) \tag{1}$$

The same shape as the electric dipole field.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.Moment(loop, I)`, `DipoleField(m, p)`, `DipolePotential(m, p)`.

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

A loop of radius 10 cm with 2 A.

```python
loop = em.Loops.About((0, 0, 0), 0.1, 2)
m = em.Magnetostatics.Moment(loop, 2.0)
print(f'm = ({abs(m[0]):.4f}, {abs(m[1]):.4f}, {m[2]:.4f}) A m2, I pi R^2 = {2 * np.pi * 0.01:.4f}')
```

```text
m = (0.0000, 0.0000, 0.0628) A m2, I pi R^2 = 0.0628
```

## Check

The dipole against Biot–Savart, closer and farther.

```python
B = em.Magnetostatics.BiotSavart(loop, 2.0)
last = 1
for d in (0.2, 0.5, 2.0):
    p = V(0.6 * d, 0, 0.8 * d)
    error = norm(B(p) - em.Magnetostatics.DipoleField(m, p)) / norm(B(p))
    print(f'r = {d} m: relative difference {error:.4f}')
    check(error < last, 'better far away')
    last = error
```

```text
r = 0.2 m: relative difference 0.2383
r = 0.5 m: relative difference 0.0357
r = 2.0 m: relative difference 0.0023
```

### Answer

A dipole: only its moment $IA$ and its direction survive, and the field falls as $1/r^3$. Magnets, loops, the Earth and many particles look like this from afar.

## Limits

Near the loop the approximation fails. Inside a permanent magnet one needs the magnetisation (5.10).

## Exercises

1. The moment of a square loop of side $a$?
2. How does the field on the axis compare with the equator at the same distance?

### Solutions

1. $Ia^2$.
2. Twice as strong.

## Summary

- $m=$ current times area.
- Far field: a dipole, $\propto 1/r^3$.
