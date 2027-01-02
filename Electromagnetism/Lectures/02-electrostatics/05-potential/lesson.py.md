# 2.5 Potential and equipotentials

**Question.** The electrostatic field has no circulation. What follows?

**You need:** 1.2, 2.2. **You get:** the potential, its level lines and the link with voltage.

## The idea

For charges at rest $\oint\vec E\cdot d\vec l = 0$, so there is a scalar **potential** $V$ with

$$\vec E = -\nabla V,\qquad V_a - V_b = \int_a^b \vec E\cdot d\vec l \tag{1}$$

For a point charge $V = Kq/r$, and potentials of several charges add as numbers. The difference $V_a - V_b$ is the **voltage** of circuit theory. Level lines of $V$ (equipotentials) cross the field lines at right angles.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Potential(charges, p)` is the potential; `Fields.PotentialOf` gives it as a function; `VectorCalculus.Gradient` checks (1).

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

The equipotentials of the dipole of 2.2, with its field lines.

```python
pair = [(1e-9, -0.5, 0, 0), (-1e-9, 0.5, 0, 0)]
E = em.Electrostatics.FieldOf(pair)
potential = em.Fields.PotentialOf(pair)
grid = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(grid, grid)
plt.figure(figsize=(6, 6))
plt.contour(X, Y, potential(np.stack([X, Y, X * 0], axis=-1)), [-16, -8, -4, -2, 2, 4, 8, 16], colors=ORANGE)
for k in range(8):
    field_line(E, -0.5 + 0.1 * np.cos((k + 0.5) * np.pi / 4), 0.1 * np.sin((k + 0.5) * np.pi / 4), 2)
frame(2)
plt.title('equipotentials (orange) and field lines (blue)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The voltage between two points, from $V$ and from two different paths of $\vec E$.

```python
a, b = V(-1, 0.5), V(1, 1)
corner = V(-1, 1.6)
second = V(1, 1.9)
legs = [(a, corner), (corner, second), (second, b)]
print(f'V(a) - V(b)  = {potential(a) - potential(b):.4f} V')
print(f'direct path  = {em.VectorCalculus.LineIntegral(E, em.Curves.Segment(a, b)):.4f} V')
print(f'another path = {sum(em.VectorCalculus.LineIntegral(E, em.Curves.Segment(p, q)) for p, q in legs):.4f} V')
```

```text
V(a) - V(b)  = 10.0794 V
direct path  = 10.0794 V
another path = 10.0794 V
```

## Check

The field is minus the slope of the potential.

```python
p = V(0.2, 0.7)
gradient = em.VectorCalculus.Gradient(potential, p)
print(f'E       = ({E(p)[0]:.3f}, {E(p)[1]:.3f})')
print(f'-grad V = ({-gradient[0]:.3f}, {-gradient[1]:.3f})')
check(norm(E(p) + gradient) < 1e-5, 'E = -grad V')
```

```text
E       = (12.589, -7.758)
-grad V = (12.589, -7.758)
```

### Answer

No circulation means the work between two points does not depend on the path, so one number per point, the potential, holds the whole field. Its differences are voltages; Kirchhoff's voltage law is the statement that the circulation is zero.

## Limits

With a changing magnetic field the circulation of $\vec E$ is **not** zero (6.2): then "the voltage between two points" depends on the path.

## Exercises

1. Potential on the plane half way between the two charges of a dipole?
2. Why do field lines cross equipotentials at right angles?

### Solutions

1. Zero.
2. Moving along a level line does not change $V$, so $\vec E$ has no component along it.

## Summary

- $\vec E = -\nabla V$ for static charges.
- Voltage is a difference of potential.
