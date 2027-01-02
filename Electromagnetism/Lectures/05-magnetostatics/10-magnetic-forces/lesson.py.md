# 5.10 Forces and torques on currents

**Question.** Two wires carry current. Do they attract or repel, and how does a motor turn?

**You need:** 5.1, 5.7. **You get:** force between wires and torque on a loop.

## The idea

A piece of wire in a field is pushed with $d\vec F=I\,d\vec l\times\vec B$. Parallel wires with currents the same way attract, per metre:

$$\frac FL=\frac{\mu_0I_1I_2}{2\pi d} \tag{1}$$

A closed loop in a uniform field feels no net force but a torque $\vec\tau=\vec m\times\vec B$, which turns its moment along the field.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.Force(wire, I, B)`, `Torque(wire, I, B)` and `ParallelWires(i1, i2, d)`.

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

100 A in two wires 10 cm apart. Then the same by integrating $I\,d\vec l\times\vec B$ over one metre of the second wire.

```python
field = em.Fields.WireAlongZ(100.0)
second = em.Curves.Segment((0.1, 0, 0), (0.1, 0, 1))
force = em.Magnetostatics.Force(second, 100.0, field)
print(f'formula {em.Magnetostatics.ParallelWires(100.0, 100.0, 0.1) * 1000:.3f} mN/m, integral F_x = {force[0] * 1000:.3f} mN (towards the first wire)')
check(abs(force[0] + em.Magnetostatics.ParallelWires(100.0, 100.0, 0.1)) < 1e-9, 'attraction')
```

```text
formula 20.000 mN/m, integral F_x = -20.000 mN (towards the first wire)
```

## The motor

A rectangle 10 cm by 5 cm with 3 A, tilted in a field of 0.5 T along $z$.

```python
B = em.Fields.Uniform((0, 0, 0.5))
for degrees in (0, 30, 90):
    loop = em.Loops.Rectangle(0.1, 0.05, degrees * np.pi / 180)
    torque = em.Magnetostatics.Torque(loop, 3.0, B)
    net = em.Magnetostatics.Force(loop, 3.0, B)
    expected = 3 * 0.005 * 0.5 * np.sin(degrees * np.pi / 180)
    print(f'tilt {degrees:2}: torque {norm(torque) * 1000:.3f} mN m, m B sin = {expected * 1000:.3f}, net force {norm(net):.3f} N')
    check(abs(norm(torque) - expected) < 1e-6, 'm x B')
```

```text
tilt  0: torque 0.000 mN m, m B sin = 0.000, net force 0.000 N
tilt 30: torque 3.750 mN m, m B sin = 3.750, net force 0.000 N
tilt 90: torque 7.500 mN m, m B sin = 7.500, net force 0.000 N
```

### Answer

Parallel currents attract, opposite ones repel. A loop in a field is twisted until its moment lines up: switch the current at the right moment and it keeps turning.

## Limits

The field of the loop itself is left out: it pushes only on itself and sums to zero for the whole rigid loop.

## Exercises

1. The energy of a dipole in a field?
2. Is there a net force in a non-uniform field?

### Solutions

1. $-\vec m\cdot\vec B$.
2. Yes, $\nabla(\vec m\cdot\vec B)$.

## Summary

- $d\vec F=I\,d\vec l\times\vec B$.
- $\vec\tau=\vec m\times\vec B$.
