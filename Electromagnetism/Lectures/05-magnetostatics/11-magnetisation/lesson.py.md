# 5.11 Magnetic materials: M and H

**Question.** Why does an iron core multiply the field of a coil?

**You need:** 5.7, 5.3. **You get:** magnetisation, H, and dia-, para- and ferromagnets.

## The idea

In matter the atomic dipoles per unit volume are the **magnetisation** $\vec M$. They act as bound currents $\vec J_b=\nabla\times\vec M$. With

$$\vec B=\mu_0(\vec H+\vec M), \qquad \nabla\times\vec H=\vec J_f \tag{1}$$

Ampère's law involves only the free currents. Linearly $\vec M=\chi\vec H$, $\mu_r=1+\chi$: **diamagnets** have a small negative $\chi$, **paramagnets** a small positive one, **ferromagnets** a huge one. A paramagnet follows Langevin: $M/M_s=\coth x-1/x$, with $x=mB/kT$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMatter.Induction(h, m)`, `ToroidField`, `Langevin`, `SphereField`.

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

A toroid of 500 turns, 2 A, radius 10 cm, with different cores (the values of $\mu_r$ are typical, not a datasheet).

```python
for core, mur in (('empty', 1), ('aluminium', 1.000021), ('copper', 0.99999), ('soft iron', 2000)):
    print(f'{core:<10} B = {em.MagneticMatter.ToroidField(500, 2.0, 0.1, mur):.6f} T')
```

```text
empty      B = 0.002000 T
aluminium  B = 0.002000 T
copper     B = 0.002000 T
soft iron  B = 4.000000 T
```

## The paramagnet

$M$ saturates when all the dipoles point along the field; at small $x$ it is linear, $x/3$ (Curie's law).

```python
x = np.linspace(0, 10, 101)
plt.figure(figsize=(8, 4))
plt.plot(x, em.MagneticMatter.Langevin(x), color=BLUE, linewidth=2, label='Langevin')
plt.plot(x, np.minimum(x / 3, 1), color=GRAY, linewidth=1.5, linestyle='--', label='x / 3')
plt.xlabel('m B / k T')
plt.ylabel('M / Ms')
plt.legend(loc='lower right')
plt.show()
check(abs(em.MagneticMatter.Langevin(0.01) - 0.01 / 3) < 1e-6, 'Curie')
```

![Figure 1](lesson.py_images/cell-008-1.png)

### Answer

The core's dipoles line up with $\vec H$ and add their own bound currents, which in iron are thousands of times the current in the coil.

## Limits

Iron is neither linear nor single-valued (5.12), and saturates at about 2 T. A core with an air gap behaves very differently.

## Exercises

1. What are the boundary conditions for $\vec B$ and $\vec H$?
2. Why does a superconductor expel the field?

### Solutions

1. Normal $B$ and tangential $H$ continuous (without surface currents).
2. It is a perfect diamagnet, $\chi=-1$.

## Summary

- $\vec H$ has the free currents as sources.
- Dia: weak, against; para: weak, along; ferro: strong.
