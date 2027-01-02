# 5.1 The field of a current: Biot and Savart

**Question.** Currents make magnetic fields. How is the field of a wire of any shape found?

**You need:** 1.1, 2.2. **You get:** the Biot-Savart sum, for a straight wire and a loop.

## The idea

A steady current $I$ is cut into pieces $I\,d\vec l$, and their fields add:

$$\vec B(\vec r) = \frac{\mu_0 I}{4\pi}\int \frac{d\vec l\times(\vec r-\vec r')}{|\vec r-\vec r'|^3} \tag{1}$$

with $\mu_0 \approx 4\pi\times10^{-7}$ H/m. It is the magnetic counterpart of Coulomb's law, with a cross product: the field goes **round** the current, by the right hand rule. Two results worth knowing: at a distance $r$ from a long wire $B = \mu_0 I/2\pi r$; on the axis of a loop of radius $R$, $B = \mu_0 I R^2/2(R^2+z^2)^{3/2}$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.BiotSavart(wire, current)` is the sum (1) over any `Curve<T>`; `LoopAxis` and `WireField` are the two formulas.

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

A loop of radius 1 m around the $x$ axis, cut by the plane of the page at the two dots. Current 1 A.

```python
B = em.Magnetostatics.BiotSavart(em.Loops.About((0, 0, 0), 1.0, 0), 1.0)
plt.figure(figsize=(6, 6))
arrows(B, 2, 12)
for y in (-0.75, -0.45, -0.15, 0.15, 0.45, 0.75):
    field_line(B, 0, y, 2)
    field_line(B, 0, y, 2, sense=-1)
dot2(0, 1)
dot2(0, -1)
frame(2)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The loop on its axis, against the formula.

```python
for x in (0, 1, 3):
    print(f'x = {x} m: sum {B(V(x, 0))[0] * 1e9:.3f} nT, formula {em.Magnetostatics.LoopAxis(1.0, 1.0, x) * 1e9:.3f} nT')
```

```text
x = 0 m: sum 628.247 nT, formula 628.319 nT
x = 1 m: sum 222.119 nT, formula 222.144 nT
x = 3 m: sum 19.867 nT, formula 19.869 nT
```

## Check

A straight wire along $z$, 200 m long, seen from 0.5 m.

```python
total = em.Magnetostatics.BiotSavart(em.Curves.Segment((0, 0, -100), (0, 0, 100)), 1.0, 20000)(V(0.5, 0))[1]
formula = em.Magnetostatics.WireField(1.0, (0.5, 0, 0))[1]
print(f'sum {total * 1e9:.3f} nT, long wire {formula * 1e9:.3f} nT')
check(abs(total / formula - 1) < 1e-3, 'long wire')
```

```text
sum 399.995 nT, long wire 400.000 nT
```

### Answer

Cut the wire into short pieces and add (1). The field circles the wire; a loop gathers it into a beam through the middle, the shape of a small magnet's field.

## Limits

(1) is for **steady** currents. A single piece of wire is not a current on its own: only closed circuits (or wires going to infinity) make sense.

## Exercises

1. Field at the centre of a loop of radius 10 cm with 1 A?
2. Two parallel wires carry current the same way: where is the field zero?

### Solutions

1. $\mu_0/0.2 \approx 6.3\ \mu$T.
2. Half way between them.

## Summary

- $d\vec B \propto I\,d\vec l\times\hat r/r^2$.
- Long wire $\mu_0I/2\pi r$; the field goes round the current.
