# 6.4 Mutual inductance and magnetic energy

**Question.** Two coils with no electrical contact: how much does the current in one affect the other?

**You need:** 6.3, 5.5. **You get:** Neumann's formula and the energy of coupled coils.

## The idea

The flux through loop 2 made by current $I_1$ is $M I_1$, with **Neumann's formula**

$$M=\frac{\mu_0}{4\pi}\oint\oint\frac{d\vec l_1\cdot d\vec l_2}{|\vec r_1-\vec r_2|} \tag{1}$$

symmetric in the two loops. The work to set up the currents is stored as

$$W=\tfrac12L_1I_1^2+\tfrac12L_2I_2^2+MI_1I_2 \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.Mutual(loop1, loop2)` is (1).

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

Two coaxial loops of radius 10 cm, at growing distance.

```python
first = em.Loops.About((0, 0, 0), 0.1, 2)
d = np.linspace(0.02, 0.4, 39)
M = np.array([em.Induction.Mutual(first, em.Loops.About((0, 0, z), 0.1, 2)) for z in d])
plt.figure(figsize=(8, 4))
plt.plot(d * 100, M * 1e9, color=BLUE, linewidth=2)
plt.xlabel('distance (cm)')
plt.ylabel('M (nH)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

Symmetry, and agreement with the flux $\oint\vec A_1\cdot d\vec l_2$ per ampere.

```python
second = em.Loops.About((0.05, 0, 0.1), 0.06, 2)
m12, m21 = em.Induction.Mutual(first, second), em.Induction.Mutual(second, first)
flux = em.VectorCalculus.LineIntegral(em.Magnetostatics.VectorPotential(first, 1.0, 200), second, 200)
print(f'M12 = {m12 * 1e9:.3f} nH, M21 = {m21 * 1e9:.3f} nH, flux per ampere {flux * 1e9:.3f} nH')
check(abs(m12 / m21 - 1) < 1e-9 and abs(flux / m12 - 1) < 1e-3, 'Neumann')
```

```text
M12 = 18.841 nH, M21 = 18.841 nH, flux per ampere 18.841 nH
```

### Answer

By the mutual inductance, which depends only on the geometry of the two loops and is the same both ways. It falls quickly with distance.

## Limits

Thin wires. (1) diverges for a loop with itself: the self-inductance depends on the thickness of the wire. $|M|\le\sqrt{L_1L_2}$.

## Exercises

1. $M$ for two perpendicular concentric loops?
2. Why is $|M|\le\sqrt{L_1L_2}$?

### Solutions

1. Zero.
2. Because (2) cannot be negative for any currents.

## Summary

- $M_{12}=M_{21}$, Neumann.
- Magnetic energy: $\tfrac12\sum M_{ij}I_iI_j$.
