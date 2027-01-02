# 2.7 The energy of a set of charges

**Question.** How much work does it take to assemble charges, and where is it kept?

**You need:** 2.5. **You get:** two formulas for the same energy.

## The idea

Bring the charges one by one from far away. Each is pushed against the potential of those already there:

$$W = \sum_{i<j}\frac{q_iq_j}{4\pi\varepsilon_0 r_{ij}} = \frac12\sum_i q_iV_i \tag{1}$$

The same energy can be written with the field alone, as if it were stored in space with density $u=\varepsilon_0E^2/2$:

$$W = \frac{\varepsilon_0}{2}\int E^2\,dV \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Energy(charges)` is (1); `FieldEnergy.Density(E, B)` is the integrand of (2); `Electrostatics.BallField` gives a field to integrate.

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

Three charges of 1 µC on a triangle of side 10 cm.

```python
three = [(1e-6, 0, 0, 0), (1e-6, 0.1, 0, 0), (1e-6, 0.05, 0.1 * np.sqrt(3) / 2, 0)]
W = em.Electrostatics.Energy(three)
print(f'W = {W:.4f} J, three pairs of {K * 1e-12 / 0.1:.4f} J')
check(abs(W - 3 * K * 1e-12 / 0.1) < 1e-9, 'three pairs')
```

```text
W = 0.2696 J, three pairs of 0.0899 J
```

## The energy in the field

A uniformly charged ball, $Q=1$ µC and $R=10$ cm. The work to build it is $W=\tfrac35 Q^2/4\pi\varepsilon_0R$. Integrate (2) in shells up to a large radius and add the tail $Q^2/8\pi\varepsilon_0R_{max}$.

```python
Q, R, far, n = 1e-6, 0.1, 5, 50000
h = far / n
x = (np.arange(n) + 0.5) * h
E = em.Electrostatics.BallField(Q, R, x)
u = np.array([em.FieldEnergy.Density((e, 0, 0), (0, 0, 0)) for e in E])
shells = u * 4 * np.pi * x ** 2 * h
field = np.sum(shells) + K * Q * Q / (2 * far)
print(f'from the field {field:.5f} J, 3/5 k Q^2 / R = {0.6 * K * Q * Q / R:.5f} J')
print(f'fraction inside the ball {np.sum(shells[x < R]) / field:.3f}')
check(abs(field / (0.6 * K * Q * Q / R) - 1) < 1e-3, 'energy in the field')
```

```text
from the field 0.05393 J, 3/5 k Q^2 / R = 0.05393 J
fraction inside the ball 0.167
```

### Answer

The work is (1). It can be booked on the charges, $\tfrac12 qV$, or in the field, $\varepsilon_0E^2/2$ per unit volume: most of the energy of the charged ball is **outside** it.

## Limits

Formula (2) applied to a point charge diverges: it counts the energy of making the charge itself, which (1) leaves out. For static charges one cannot tell where the energy "is"; waves (7.7) give the field picture its meaning.

## Exercises

1. What is $W$ for two opposite charges?
2. How does the energy of the ball change if $R$ is halved?

### Solutions

1. Negative: $-q^2/4\pi\varepsilon_0 d$.
2. It doubles.

## Summary

- $W=\tfrac12\sum q_iV_i$ or $\tfrac{\varepsilon_0}{2}\int E^2dV$.
- The field carries energy density $\varepsilon_0E^2/2$.
