# 6.2 Moving loops and changing fields

**Question.** A voltage appears when the loop moves and when the field changes. Is it the same physics?

**You need:** 1.5, 6.1. **You get:** motional emf and the induced electric field.

## The idea

Two mechanisms, one flux rule:

- the **conductor moves** in a fixed field: its charges feel $q\,\vec v\times\vec B$, and $\mathcal E = \oint(\vec v\times\vec B)\cdot d\vec l$;
- the **field changes** and nothing moves: there must be an electric field,

$$\oint_{\partial S}\vec E\cdot d\vec l = -\int_S\frac{\partial\vec B}{\partial t}\cdot d\vec A\qquad\Longleftrightarrow\qquad\nabla\times\vec E = -\frac{\partial\vec B}{\partial t} \tag{1}$$

(1) is the **Maxwell–Faraday** equation. It holds with or without a wire. Faraday's law for circuits (6.1) is (1) plus the motional part.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.InducedField` is the field of the changing flux; `Induction.MotionalEmf(conductor, velocity, B)` is $\oint(\vec v\times\vec B)\cdot d\vec l$.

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

Inside a long solenoid of radius 1 m the field grows at 1 T/s, outside it is zero. The induced $\vec E$ circles the axis.

```python
E = em.Fields.Induced(1.0, 1.0)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(E, 2, 12)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
frame(2)
plt.title('induced E when B (out of the page) grows')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The curl is $-dB/dt$ inside and zero outside, yet the circulation outside is not zero: the loop surrounds the changing flux.

```python
print(f'curl inside  (r = 0.5): {em.VectorCalculus.Curl(E, (0.5, 0, 0))[2]:.3f}')
print(f'curl outside (r = 1.5): {abs(em.VectorCalculus.Curl(E, (1.5, 0, 0))[2]):.3f}')
for r in (0.5, 1.5, 3):
    print(f'circulation at r = {r:g}: {em.VectorCalculus.LineIntegral(E, em.Curves.Circle((0, 0, 0), r)):.3f}')
```

```text
curl inside  (r = 0.5): -1.000
curl outside (r = 1.5): 0.000
circulation at r = 0.5: -0.785
circulation at r = 1.5: -3.142
circulation at r = 3: -3.142
```

## Check

The other mechanism: a bar of length 0.2 m slides on rails at 3 m/s in 0.5 T. The force per charge, and the change of the area, give the same voltage.

```python
length, v, b = 0.2, 3, 0.5
by_force = em.Induction.MotionalEmf(em.Curves.Segment((0, 0, 0), (0, length, 0)), em.Fields.Uniform((v, 0, 0)), em.Fields.Uniform((0, 0, b)))

def flux_at(time):
    return b * (1 + v * time) * length

by_flux = -(flux_at(0.1) - flux_at(0)) / 0.1
print(f'v x B along the bar {by_force:.3f} V, -dPhi/dt {by_flux:.3f} V')
check(abs(by_force - by_flux) < 1e-9, 'motional emf')
```

```text
v x B along the bar -0.300 V, -dPhi/dt -0.300 V
```

### Answer

Two mechanisms that give the same number. A moving conductor: the magnetic force on its charges. A changing field: a new electric field whose circulation is not zero. Which is which depends on the observer, and that observation led to relativity.

## Limits

The flux rule can mislead when the path of the current jumps from one conductor to another (sliding contacts on a disc): then use the force law directly.

## Exercises

1. Induced $E$ at 0.5 m from the axis for $dB/dt = 2$ T/s, inside.
2. Why has a transformer no moving parts?

### Solutions

1. $r/2\cdot dB/dt = 0.5$ V/m.
2. The primary's alternating current changes the flux, which is enough.

## Summary

- $\nabla\times\vec E=-\partial_t\vec B$.
- Induced electric fields are not gradients: voltage depends on the path.
