# 10.6 The field tensor and the invariants

**Question.** If E and B mix when one changes frame, what stays the same?

**You need:** 10.4. **You get:** the field tensor and two invariants.

## The idea

$\vec E$ and $\vec B$ are six parts of one antisymmetric tensor $F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu$, which transforms as $F'=\Lambda F\Lambda^T$. Two combinations do not change:

$$E^2-c^2B^2, \qquad \vec E\cdot\vec B \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Tensor(E, B)`, `BoostTensor(F, β)`, `BoostFields` and `Invariants`.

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

A boost by the tensor and by the field formulas.

```python
E, B = (100, 200, -50), (1e-7, -3e-7, 5e-7)
e, b = em.Relativity.BoostFields(E, B, 0.6)
F = em.Relativity.BoostTensor(em.Relativity.Tensor(E, B), 0.6)
print(f"E' = ({e[0]:.3f}, {e[1]:.3f}, {e[2]:.3f}) V/m")
print(f'from the tensor: ({F[1, 0] * C0:.3f}, {F[2, 0] * C0:.3f}, {F[3, 0] * C0:.3f}) V/m')
check(abs(F[2, 0] * C0 - e[1]) < 1e-9 and abs(F[2, 1] - b[2]) < 1e-15, 'the same transformation')
```

```text
E' = (100.000, 137.578, -129.953) V/m
from the tensor: (100.000, 137.578, -129.953) V/m
```

## The invariants

```python
for beta in (0, 0.6, 0.99):
    eb, bb = em.Relativity.BoostFields(E, B, beta)
    difference, product = em.Relativity.Invariants(eb, bb)
    print(f'beta = {beta:g}: E^2 - c^2 B^2 = {difference:.3f}, E.B = {product:.4E}')
    check(abs(difference / em.Relativity.Invariants(E, B)[0] - 1) < 1e-9, 'invariant')
```

```text
beta = 0: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-05
beta = 0.6: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-05
beta = 0.99: E^2 - c^2 B^2 = 21043.569, E.B = -7.5000E-05
```

### Answer

$E^2-c^2B^2$ and $\vec E\cdot\vec B$. A field that is purely electric in one frame can have a magnetic part in another, but never become purely magnetic.

## Limits

Both invariants vanish for a plane wave: every observer sees $E=cB$ and $E\perp B$.

## Exercises

1. If $\vec E\perp\vec B$ and $E<cB$, which frame is simplest?
2. How many independent components has $F^{\mu\nu}$?

### Solutions

1. One with no electric field, moving at $E/B$.
2. Six.

## Summary

- $E$ and $B$ form one tensor.
- Invariants: $E^2-c^2B^2$, $E\cdot B$.
