# 1.8 The map of the laws

**Question.** Lists of "the laws of electromagnetism" have eight, twelve or more entries. How many are independent?

**You need:** 1.2 to 1.5. **You get:** the plan of the course.

## The idea

The core is **four equations and one force**. In integral form, and at a point:

| Law | Integral form | Local form | Lesson |
|---|---|---|---|
| Gauss, electric | $\oint\vec E\cdot d\vec A = q/\varepsilon_0$ | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | 2.3 |
| Gauss, magnetic | $\oint\vec B\cdot d\vec A = 0$ | $\nabla\cdot\vec B=0$ | 5.2 |
| Faraday | $\oint\vec E\cdot d\vec l = -\int\partial_t\vec B\cdot d\vec A$ | $\nabla\times\vec E=-\partial_t\vec B$ | 6.2 |
| Ampère–Maxwell | $\oint\vec B\cdot d\vec l = \mu_0 I+\mu_0\varepsilon_0\int\partial_t\vec E\cdot d\vec A$ | $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ | 7.2 |
| Lorentz force | | $\vec F=q(\vec E+\vec v\times\vec B)$ | 7.4 |

The others **follow** or describe **matter**:

- Coulomb's law is the static field of a point charge (2.1); charge conservation follows from Gauss and Ampère–Maxwell (7.2);
- Poynting's theorem (energy, 7.7) and the boundary conditions (4.2) follow from the four;
- Ohm's law $\vec J=\sigma\vec E$ is a property of some materials, not a law of the fields (4.4);
- "Maxwell–Ampère" and "Ampère–Maxwell" are one equation under two names.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

Each row of the table has its code in the library: `Electrostatics`, `Magnetostatics`, `Induction`, `Maxwell`, `ChargeDynamics`, `FieldEnergy`, `Waves`, `Radiation`, `Relativity`. `Maxwell.Residuals` says how far two given fields are from solving the four equations.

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

A check that ties two of the tools together: the field of a fluid that goes round and out, $\vec F=(x-y,\;x+y,\;0)$.

```python
F = em.Fields.Linear((1, -1, 0), (1, 1, 0), (0, 0, 0))
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(F, 1.6, 11)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
frame(1.6)
plt.title('the outflow is flux, the turning is circulation')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The two local numbers of the field. Each of Maxwell's four equations fixes one of them, for $\vec E$ or for $\vec B$.

```python
p0 = (0.4, -0.3, 0)
print(f'divergence {em.VectorCalculus.Divergence(F, p0):.3f}')
c = em.VectorCalculus.Curl(F, p0)
print(f'curl ({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})')
```

```text
divergence 2.000
curl (0.000, 0.000, 2.000)
```

## Check

The circulation round the unit circle is the curl times the area, $2\pi$.

```python
around = em.VectorCalculus.LineIntegral(F, em.Curves.Circle((0, 0, 0), 1.0))
print(f'circulation {around:.3f}')
check(abs(around - 2 * np.pi) < 1e-4, 'Stokes on the unit disc')
```

```text
circulation 6.283
```

### Answer

Four field equations and one force law. A vector field is pinned down, with suitable conditions far away, by its divergence and its curl: that is why there are two equations for $\vec E$ and two for $\vec B$. The rest of the usual lists are consequences, special cases or properties of materials.

## Limits

This is **classical** electromagnetism. Very weak light and atoms need quantum theory. Inside materials the equations are usually written with $\vec D$ and $\vec H$ (4.2).

## Exercises

1. Which of the four equations contain a time derivative?
2. Which ones involve the sources $\rho$ and $\vec J$?

### Solutions

1. Faraday and Ampère–Maxwell.
2. Gauss electric ($\rho$) and Ampère–Maxwell ($\vec J$).

## Summary

- Four equations say how fields are made; the Lorentz force says what they do.
- Divergence and curl are the two things a law can fix.
