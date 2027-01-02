# 7.8 Momentum of the field and the stress tensor

**Question.** If fields carry energy, do they carry momentum and push on surfaces?

**You need:** 7.7. **You get:** Maxwell's stress tensor and radiation pressure.

## The idea

The field has momentum density $\vec g=\varepsilon_0\vec E\times\vec B=\vec S/c^2$. The force through a surface is given by the **stress tensor**

$$T_{ij}=\varepsilon_0\left(E_iE_j-\tfrac12\delta_{ij}E^2\right)+\frac1{\mu_0}\left(B_iB_j-\tfrac12\delta_{ij}B^2\right) \tag{1}$$

The force on everything inside a closed surface, in a static situation, is $\oint T\cdot d\vec A$. Along field lines there is tension, across them pressure.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.MomentumDensity`, `Stress`, `Traction(E, B, n)`; `Electrostatics.Force` to compare.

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

The force between two equal charges from the field alone: integrate $T\cdot\hat n$ over the plane halfway between them.

```python
a, b = (1e-6, -0.5, 0, 0), (1e-6, 0.5, 0, 0)
E = em.Electrostatics.FieldOf([a, b])
rho = np.concatenate([np.linspace(0, 5, 1001), np.linspace(5, 60, 1101)[1:]])
mid, width = (rho[1:] + rho[:-1]) / 2, np.diff(rho)
values = E(np.stack([mid * 0, mid, mid * 0], axis=-1))
force = sum(em.FieldEnergy.Traction(e, (0, 0, 0), (-1, 0, 0))[0] * 2 * np.pi * r * w for e, r, w in zip(values, mid, width))
coulomb = em.Electrostatics.Force(b, a)[0]
print(f'through the plane {force * 1000:.3f} mN, Coulomb {coulomb * 1000:.3f} mN')
check(abs(force / coulomb - 1) < 2e-3, 'stress')
```

```text
through the plane 8.986 mN, Coulomb 8.988 mN
```

## Light pushes

For a plane wave on a black surface the traction is the momentum arriving per second, $I/c$.

```python
E0 = em.Waves.Amplitude(1361.0)
e, bb = (0, E0, 0), (0, 0, E0 / C0)
push = em.FieldEnergy.Traction(e, bb, (-1, 0, 0))
g = em.FieldEnergy.MomentumDensity(e, bb)
print(f'traction {push[0] * 1e6:.3f} uPa, c g = {g[0] * C0 * 1e6:.3f} uPa (peak values)')
check(abs(push[0] - g[0] * C0) < 1e-12, 'momentum flux')
```

```text
traction 9.080 uPa, c g = 9.080 uPa (peak values)
```

### Answer

Yes. The field carries momentum $\vec S/c^2$ per unit volume and stresses $T_{ij}$; with them Newton's third law holds again for moving charges.

## Limits

In matter the split of momentum between field and material is subtle. The stress is a bookkeeping of forces on charges: it needs the charges to act on.

## Exercises

1. The electrostatic pressure on a charged conductor?
2. Is there field momentum in static crossed $E$ and $B$?

### Solutions

1. $\sigma^2/2\varepsilon_0=\varepsilon_0E^2/2$, outwards.
2. Yes, although nothing moves: it is balanced by hidden momentum in the sources.

## Summary

- $\vec g=\varepsilon_0\vec E\times\vec B$.
- Forces can be computed from the field on a surface, with $T_{ij}$.
