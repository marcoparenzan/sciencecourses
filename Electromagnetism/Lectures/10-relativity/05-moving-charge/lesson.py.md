# 10.5 The field of a moving charge

**Question.** What is the field of a charge that flies past at nearly the speed of light?

**You need:** 10.1, 9.1. **You get:** the flattened Coulomb field.

## The idea

Boost the Coulomb field. For a charge now at the origin moving along $x$:

$$\vec E=\frac{q}{4\pi\varepsilon_0}\frac{\gamma\,\vec r}{(\gamma^2x^2+y^2+z^2)^{3/2}}, \qquad \vec B=\frac{\vec v\times\vec E}{c^2} \tag{1}$$

It points from the **present** position, weaker ahead by $1/\gamma^2$ and stronger sideways by $\gamma$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.MovingChargeField(q, β, p)` is (1); `Radiation.LienardWiechert` computes the same from the retarded time.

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

The strength at a fixed distance, as a polar curve.

```python
th = np.linspace(0, 2 * np.pi, 361)
plt.figure(figsize=(7, 6))
for beta, color in ((0.0, GRAY), (0.6, BLUE), (0.9, ORANGE)):
    size = np.array([norm(em.Relativity.MovingChargeField(1 / K, beta, (np.cos(a), np.sin(a), 0))) for a in th])
    plt.plot(size * np.cos(th), size * np.sin(th), color=color, linewidth=2, label=f'beta = {beta:g}')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

Against the retarded fields of the same uniform motion.

```python
position, velocity, acceleration = em.Trajectories.Uniform(0.8)
for p in (V(1, 0), V(0, 1), V(0.5, -0.7)):
    e, b = em.Radiation.LienardWiechert(1e-9, position, velocity, acceleration, p, 0.0)
    closed = em.Relativity.MovingChargeField(1e-9, 0.8, p)
    print(f'at ({p[0]:g}, {p[1]:g}): retarded {norm(e):.4f}, closed form {norm(closed):.4f} V/m')
    check(norm(e - closed) < 1e-5, 'same field')
```

```text
at (1, 0): retarded 3.2355, closed form 3.2355 V/m
at (0, 1): retarded 14.9793, closed form 14.9793 V/m
at (0.5, -0.7): retarded 9.9962, closed form 9.9962 V/m
```

### Answer

A Coulomb field squeezed into a disc across the motion: a short, strong pulse for anyone it passes.

## Limits

Uniform motion for all past time. A sudden stop or turn leaves the disc flying on as radiation.

## Exercises

1. By what factor is the sideways field larger at $\beta=0.9$?
2. Does a uniformly moving charge radiate?

### Solutions

1. $\gamma=2.29$.
2. No: its field falls as $1/r^2$.

## Summary

- Sideways $\times\gamma$, ahead $\div\gamma^2$.
- Radial from the present position.
