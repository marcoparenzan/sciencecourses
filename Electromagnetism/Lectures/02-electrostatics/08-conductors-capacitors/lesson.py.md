# 2.8 Conductors and capacitance

**Question.** What does a piece of metal do to a field, and how much charge does a pair of conductors hold per volt?

**You need:** 2.3, 2.5. **You get:** the rules of conductors and the capacitance of four shapes.

## The idea

In a conductor charges move until nothing pushes them. At rest therefore: $\vec E=0$ inside, the whole conductor is at one potential, the net charge sits on the surface, and just outside $E=\sigma/\varepsilon_0$, along the normal.

Two conductors with charges $\pm Q$ differ in potential by $V$ proportional to $Q$. The ratio is the **capacitance**:

$$C=\frac{Q}{V}, \qquad W=\tfrac12 CV^2 \tag{1}$$

Plates: $\varepsilon_0A/d$. Concentric spheres: $4\pi\varepsilon_0\,ab/(b-a)$. Coaxial cylinders, per metre: $2\pi\varepsilon_0/\ln(b/a)$. Two wires, per metre: $\pi\varepsilon_0/\mathrm{arccosh}(d/2a)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Capacitance.ParallelPlates`, `Spheres`, `IsolatedSphere`, `Coaxial`, `TwinWire`.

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

```python
print(f'plates 20 cm x 20 cm, 1 mm : {em.Capacitance.ParallelPlates(0.04, 1e-3, 1) * 1e12:.1f} pF')
print(f'spheres 10 and 11 cm       : {em.Capacitance.Spheres(0.10, 0.11) * 1e12:.1f} pF')
print(f'the Earth alone            : {em.Capacitance.IsolatedSphere(6.371e6) * 1e6:.1f} uF')
print(f'coaxial cable, b/a = 3     : {em.Capacitance.Coaxial(1.0, 3.0) * 1e12:.1f} pF/m')
print(f'twin wire, d/a = 10        : {em.Capacitance.TwinWire(1.0, 10.0) * 1e12:.1f} pF/m')
```

```text
plates 20 cm x 20 cm, 1 mm : 354.2 pF
spheres 10 and 11 cm       : 122.4 pF
the Earth alone            : 708.9 uF
coaxial cable, b/a = 3     : 50.6 pF/m
twin wire, d/a = 10        : 12.1 pF/m
```

## Check

For the spheres, integrate the field $Q/4\pi\varepsilon_0r^2$ from $a$ to $b$ to get $V$, then divide.

```python
charge, a, b = 1e-9, 0.10, 0.11
E = em.Electrostatics.FieldOf([(charge, 0, 0, 0)])
volts = em.VectorCalculus.LineIntegral(E, em.Curves.Segment((a, 0, 0), (b, 0, 0)))
print(f'V = {volts:.3f} V, Q / V = {charge / volts * 1e12:.3f} pF')
check(abs(charge / volts / em.Capacitance.Spheres(a, b) - 1) < 1e-6, 'C of two spheres')
```

```text
V = 8.171 V, Q / V = 122.392 pF
```

### Answer

A conductor removes the field from its inside and fixes its surface at one potential. Capacitance is geometry times $\varepsilon_0$: size over gap.

## Limits

The plate formula ignores the fringing field at the edges (3.7). At high frequency the charges do not have time to reach equilibrium (8.5).

## Exercises

1. How does $C$ of plates change if the gap is doubled?
2. A hollow conductor with no charge inside: what is the field in the cavity?

### Solutions

1. It halves.
2. Zero: the cavity is shielded.

## Summary

- In a conductor at rest: $E=0$, one potential, charge on the surface.
- $C=Q/V$ depends only on the geometry (and the insulator).
