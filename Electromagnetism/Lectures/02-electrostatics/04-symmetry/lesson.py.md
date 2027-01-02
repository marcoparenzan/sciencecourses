# 2.4 Gauss at work: sphere, line, plane

**Question.** When does Gauss's law give the field directly, without adding over the charges?

**You need:** 2.3. **You get:** the fields of three symmetric charges, checked by direct sums.

## The idea

With enough symmetry, choose a surface on which $E$ is constant:

| Charge | Surface | Field |
|---|---|---|
| Ball of charge $Q$, radius $R$ | sphere | $KQr/R^3$ inside, $KQ/r^2$ outside |
| Line, $\lambda$ C/m | cylinder | $\lambda/2\pi\varepsilon_0 r$ |
| Plane, $\sigma$ C/m² | flat box | $\sigma/2\varepsilon_0$ |

One, two, three directions of symmetry: the field falls as $1/r^2$, $1/r$, or not at all.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.BallField`, `LineField`, `PlaneField` are the table; `SegmentField` and `DiscField` are the finite line and disc.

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

The three laws, all equal to 1 at $r=1$.

```python
r = np.linspace(0.05, 3, 120)
plt.figure(figsize=(8, 4.5))
plt.plot(r, em.Electrostatics.BallField(1 / K, 1.0, r), color=BLUE, linewidth=2, label='ball')
plt.plot(r, em.Electrostatics.LineField(2 * np.pi * EPS0, r), color=ORANGE, linewidth=2, label='line')
plt.plot(r, np.full(len(r), em.Electrostatics.PlaneField(2 * EPS0)), color=GREEN, linewidth=2, label='plane')
plt.xlabel('distance')
plt.ylim(0, 4)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A **line** of length $2L$, $\lambda = 1$ nC/m, at $r=0.5$ m: add the pieces and let $L$ grow.

```python
lam, at = 1e-9, 0.5
for half in (0.5, 5, 50):
    print(f'L = {half:3g} m: E = {em.Electrostatics.SegmentField(lam, half, at):.3f} V/m')
print(f'Gauss, infinite line: {em.Electrostatics.LineField(lam, at):.3f} V/m')
```

```text
L = 0.5 m: E = 25.421 V/m
L =   5 m: E = 35.772 V/m
L =  50 m: E = 35.948 V/m
Gauss, infinite line: 35.950 V/m
```

## Check

A **disc** of radius $R$, $\sigma = 1$ nC/m², at 0.1 m from its centre: add the rings.

```python
sigma, z0 = 1e-9, 0.1
for radius in (0.1, 1, 10):
    print(f'R = {radius:3g} m: E = {em.Electrostatics.DiscField(sigma, radius, z0):.3f} V/m')
print(f'Gauss, infinite plane: {em.Electrostatics.PlaneField(sigma):.3f} V/m')
check(abs(em.Electrostatics.DiscField(sigma, 10, z0) / em.Electrostatics.PlaneField(sigma) - 1) < 0.02, 'a wide disc is a plane')
```

```text
R = 0.1 m: E = 16.540 V/m
R =   1 m: E = 50.851 V/m
R =  10 m: E = 55.906 V/m
Gauss, infinite plane: 56.470 V/m
```

### Answer

For a ball, a long line and a wide plane, symmetry says where the field points and where it is constant, so the flux is just field times area. The direct sums approach the same values as the line and the disc grow.

## Limits

Infinite lines and planes do not exist. The formulas hold near the middle, at distances small compared with the size.

## Exercises

1. Field between two parallel planes with $+\sigma$ and $-\sigma$?
2. Field inside a hollow charged sphere?

### Solutions

1. $\sigma/\varepsilon_0$ between them, zero outside: the parallel plate capacitor.
2. Zero: no charge inside the Gaussian sphere.

## Summary

- Sphere $1/r^2$, line $1/r$, plane constant.
- Gauss gives the field only with symmetry.
