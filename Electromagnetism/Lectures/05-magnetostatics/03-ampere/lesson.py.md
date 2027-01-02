# 5.3 Ampère's law

**Question.** What is the circulation of the magnetic field round a loop?

**You need:** 1.2, 5.1. **You get:** Ampère's law for steady currents, and the solenoid.

## The idea

For **steady** currents

$$\oint_C\vec B\cdot d\vec l = \mu_0 I_{\text{through}}\qquad\Longleftrightarrow\qquad\nabla\times\vec B=\mu_0\vec J \tag{1}$$

Only the current **linked** with the loop counts. Its sign follows the right hand rule. With symmetry it gives the field at once: long wire $\mu_0I/2\pi r$, long solenoid with $n$ turns per metre $\mu_0 n I$. When currents change in time it needs one more term (7.2).

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.LineIntegral` of `Fields.WireAlongZ` is the left side of (1); `Magnetostatics.SolenoidAxis` adds the loops of a solenoid.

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

A wire coming out of the page and three loops.

```python
B = em.Fields.WireAlongZ(1.0)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(B, 2, 12)
plt.plot(0.5 * np.cos(t), 0.5 * np.sin(t), color=ORANGE, linewidth=2)
plt.plot([-1.2, 1.2, 1.2, -1.2, -1.2], [-1.2, -1.2, 1.2, 1.2, -1.2], color=GREEN, linewidth=2)
plt.plot(1.4 + 0.4 * np.cos(t), 1.4 + 0.4 * np.sin(t), color=PURPLE, linewidth=2)
dot2(0, 0)
frame(2)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The three circulations, in units of $\mu_0 \cdot 1$ A.

```python
circle = em.VectorCalculus.LineIntegral(B, em.Curves.Circle((0, 0, 0), 0.5))
corners = [(-1.2, -1.2, 0), (1.2, -1.2, 0), (1.2, 1.2, 0), (-1.2, 1.2, 0), (-1.2, -1.2, 0)]
square = sum(em.VectorCalculus.LineIntegral(B, em.Curves.Segment(corners[i], corners[i + 1])) for i in range(4))
aside = em.VectorCalculus.LineIntegral(B, em.Curves.Circle((1.4, 1.4, 0), 0.4))
print(f'circle {circle / MU0:.4f}, square {square / MU0:.4f}, loop aside {abs(aside) / MU0:.4f}')
```

```text
circle 1.0000, square 1.0000, loop aside 0.0000
```

## Check

A solenoid: 1000 turns, 1 m long, radius 5 cm, 1 A. Add the fields of the loops (5.1) at the centre.

```python
total = em.Magnetostatics.SolenoidAxis(1.0, 1000, 0.05, 1.0, 0.0)
print(f'sum of loops {total * 1e3:.4f} mT, mu0 n I {MU0 * 1000 * 1e3:.4f} mT')
check(abs(total / (MU0 * 1000) - 1) < 0.01, 'solenoid')
```

```text
sum of loops 1.2504 mT, mu0 n I 1.2566 mT
```

### Answer

The circulation is $\mu_0$ times the current linked with the loop: the same for the circle and the square, zero for the loop aside. With symmetry this gives the field, as Gauss's law does for charges.

## Limits

As written it holds only for steady currents. Applied to a charging capacitor it gives two different answers: 7.2 repairs it.

## Exercises

1. A loop encircles two wires with opposite currents $I$. Circulation?
2. Field inside a hollow pipe carrying current along its length?

### Solutions

1. Zero.
2. Zero: no current is linked with a loop inside.

## Summary

- $\oint\vec B\cdot d\vec l = \mu_0 I$.
- Solenoid: $B=\mu_0 nI$.
