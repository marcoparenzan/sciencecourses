# 2.6 The multipole expansion

**Question.** Far from a group of charges, how much of their arrangement can still be seen?

**You need:** 2.5. **You get:** monopole, dipole and quadrupole.

## The idea

For $r$ much larger than the size of the group, the potential is a series in $1/r$:

$$V = \frac{1}{4\pi\varepsilon_0}\left[\frac{Q}{r} + \frac{\vec p\cdot\vec r}{r^3} + \frac12\sum_{ij}\frac{Q_{ij}x_ix_j}{r^5} + \dots\right] \tag{1}$$

with the total charge $Q=\sum q$, the **dipole moment** $\vec p=\sum q\vec r$ and the **quadrupole tensor** $Q_{ij}=\sum q\,(3x_ix_j-r^2\delta_{ij})$. The first term that is not zero dominates far away.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.DipoleMoment`, `Quadrupole` and `MultipolePotential(charges, p, order)` are the terms of (1); `Potential` is the exact sum; `DipoleForce` is the push between two dipoles.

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

Three charges with total charge 1 nC, at 1, 3 and 10 m.

```python
group = [(1e-9, 0.1, 0, 0), (-1e-9, -0.1, 0.1, 0), (1e-9, 0, -0.2, 0)]
moment = em.Electrostatics.DipoleMoment(group)
potential = em.Fields.PotentialOf(group)
print(f'Q = {sum(c[0] for c in group) * 1e9:g} nC, p = ({moment[0] * 1e9:.2f}, {moment[1] * 1e9:.2f}) nC m')
for d in (1, 3, 10):
    p = V(0.6 * d, 0.8 * d)
    exact = potential(p)
    errors = [abs(em.Electrostatics.MultipolePotential(group, p, k) / exact - 1) for k in range(3)]
    print(f'r = {d:2} m: relative error monopole {errors[0]:.1E}, dipole {errors[1]:.1E}, quadrupole {errors[2]:.1E}')
    check(errors[2] < errors[1] < errors[0], 'each term helps')
```

```text
Q = 1 nC, p = (0.20, -0.30) nC m
r =  1 m: relative error monopole 1.0E-01, dipole 3.0E-02, quadrupole 9.5E-04
r =  3 m: relative error monopole 3.8E-02, dipole 3.2E-03, quadrupole 2.3E-05
r = 10 m: relative error monopole 1.2E-02, dipole 2.8E-04, quadrupole 4.8E-07
```

## The quadrupole

Four charges with no total charge and no dipole moment: the potential falls as $1/r^3$.

```python
square = [(1e-9, 0.1, 0.1, 0), (-1e-9, -0.1, 0.1, 0), (1e-9, -0.1, -0.1, 0), (-1e-9, 0.1, -0.1, 0)]
potential = em.Fields.PotentialOf(square)
near, far = potential(V(3, 2)), potential(V(30, 20))
print(f'V falls by {near / far:.1f} when r grows by 10')
check(abs(near / far - 1000) < 10, 'inverse cube')
```

```text
V falls by 1000.6 when r grows by 10
```

## Two dipoles

The dipole is the object left when $Q=0$. Its energy in a field is $-\vec p\cdot\vec E$, so two dipoles push each other with a force that falls as $1/r^4$.

```python
pa, pb, d = V(1e-9, 0), V(2e-9, 1e-9), V(0.5, 0.3)
push = em.Electrostatics.DipoleForce(pa, pb, d)
h = 1e-5
slope = np.array([np.dot(pb, em.Electrostatics.DipoleField(pa, d + step) - em.Electrostatics.DipoleField(pa, d - step)) / (2 * h) for step in np.eye(3) * h])
print(f'force ({push[0] * 1e6:.4f}, {push[1] * 1e6:.4f}) uN, gradient of p.E ({slope[0] * 1e6:.4f}, {slope[1] * 1e6:.4f}) uN')
check(norm(push - slope) < 1e-6 * norm(push), 'force between dipoles')
```

```text
force (-0.5918, -0.7071) uN, gradient of p.E (-0.5918, -0.7071) uN
```

### Answer

Only the lowest non-zero moment: first the total charge, then the dipole, then the quadrupole. Each further detail is suppressed by one more power of size over distance.

## Limits

The series converges only outside the sphere that contains all the charges. When $Q\ne0$ the dipole moment depends on the choice of origin.

## Exercises

1. Which is the first non-zero moment of a water molecule?
2. Show that $\vec p$ does not depend on the origin when $Q=0$.

### Solutions

1. The dipole: neutral, with the charges not centred.
2. Moving the origin by $\vec a$ changes $\vec p$ by $-Q\vec a=0$.

## Summary

- Far away a group of charges looks like $Q$, then $\vec p$, then $Q_{ij}$.
- Their potentials fall as $1/r$, $1/r^2$, $1/r^3$.
