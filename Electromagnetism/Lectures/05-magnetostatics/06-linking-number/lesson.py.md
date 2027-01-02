# 5.6 Ampère's law and topology: linking

**Question.** The circulation of B round a wire does not depend on the shape of the loop. What does it depend on?

**You need:** 5.3. **You get:** Gauss's linking number.

## The idea

$\oint\vec B\cdot d\vec l=\mu_0I\cdot n$, where $n$ counts how many times the loop winds round the current. If the current is itself a closed wire $C'$, Biot–Savart turns this into a double integral that counts how two curves are linked:

$$n=\frac{1}{4\pi}\oint_{C}\oint_{C'}\frac{(\vec r-\vec r')\cdot(d\vec r\times d\vec r')}{|\vec r-\vec r'|^3} \tag{1}$$

It is a whole number, unchanged by any deformation in which the curves do not cross.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.LinkingNumber(a, b)` is (1); `Loops.About(centre, radius, axis)` builds the circles.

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

Two linked circles, the same circles pulled apart, and a large loop that encloses the wire.

```python
wire = em.Loops.About((0, 0, 0), 1.0, 2)
loops = [('linked', em.Loops.About((1, 0, 0), 0.5, 1)), ('linked, larger', em.Loops.About((1.3, 0, 0), 0.9, 1)), ('apart', em.Loops.About((3, 0, 0), 0.5, 1))]
B = em.Magnetostatics.BiotSavart(wire, 1.0, 400)
for name, loop in loops:
    n = em.Magnetostatics.LinkingNumber(loop, wire)
    ampere = em.VectorCalculus.LineIntegral(B, loop, 400) / MU0
    print(f'{name:<15} linking number {abs(n):.3f}, circulation / mu0 I {abs(ampere):.3f}')
    check(abs(n - ampere) < 0.01, 'Ampere')
```

```text
linked          linking number 1.000, circulation / mu0 I 1.000
linked, larger  linking number 1.000, circulation / mu0 I 1.000
apart           linking number 0.000, circulation / mu0 I 0.000
```

### Answer

Only on how many times the loop links the current. Ampère's law is a statement about topology as much as about fields.

## Limits

Linking number zero does not mean that two curves can be separated. The numerical integral is poor when the curves come very close.

## Exercises

1. What is $n$ for a loop that goes twice round the wire?
2. What happens to the sign if one current is reversed?

### Solutions

1. 2.
2. It changes.

## Summary

- The circulation counts windings.
- Gauss's double integral gives the linking number of two curves.
