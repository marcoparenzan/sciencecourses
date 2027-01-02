# 7.9 Potentials and gauge freedom

**Question.** With fields that change in time, can E and B still come from potentials, and are these unique?

**You need:** 7.3, 5.5. **You get:** the potentials and gauge transformations.

## The idea

Two of Maxwell's equations are solved identically by

$$\vec B=\nabla\times\vec A, \qquad \vec E=-\nabla\phi-\partial_t\vec A \tag{1}$$

The change $\vec A\to\vec A+\nabla\chi$, $\phi\to\phi-\partial_t\chi$ leaves both fields as they are. In the **Lorenz gauge**, $\nabla\cdot\vec A+\partial_t\phi/c^2=0$, each potential obeys a wave equation with its source.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Fields.PlaneWavePotentials(E0, k, g)` are the potentials of a plane wave in the gauge $\chi=g\sin(kx-\omega t)$; `Maxwell.FromPotentials` is (1).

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

Three very different pairs of potentials, one field.

```python
at = (0.3, 0.2, 0)
time, dx = 1e-9, 1e-5
dt = dx / C0
E, B = em.Fields.PlaneWave(1.0, 2.0)
for g in (0.0, 1 / C0, 5 / C0):
    phi, A = em.Fields.PlaneWavePotentials(1.0, 2.0, g)
    e, b = em.Maxwell.FromPotentials(phi, A, at, time, dx, dt)
    print(f'g c = {g * C0:g}: phi = {phi(at, time):.3f}, A_x = {A(at, time)[0] * C0:.3f} / c, E_y = {e[1]:.5f}, c B_z = {b[2] * C0:.5f}')
    check(norm(e - E(at, time)) < 1e-4 and norm(b - B(at, time)) * C0 < 1e-4, 'same fields')
```

```text
g c = 0: phi = 0.000, A_x = 0.000 / c, E_y = 1.00000, c B_z = 1.00000
g c = 1: phi = 2.000, A_x = 2.000 / c, E_y = 1.00000, c B_z = 1.00000
g c = 5: phi = 10.000, A_x = 10.000 / c, E_y = 1.00000, c B_z = 1.00000
```

### Answer

Yes, by (1), and they are far from unique: a whole family related by an arbitrary function $\chi$ gives the same physics.

## Limits

Potentials are a tool: classically only $\vec E$ and $\vec B$ are measured. In quantum mechanics the circulation of $\vec A$ has effects of its own.

## Exercises

1. The Coulomb gauge condition?
2. Which gauge is invariant under Lorentz transformations?

### Solutions

1. $\nabla\cdot\vec A=0$.
2. The Lorenz gauge.

## Summary

- $\vec E=-\nabla\phi-\partial_t\vec A$, $\vec B=\nabla\times\vec A$.
- $\chi$ changes the potentials and not the fields.
