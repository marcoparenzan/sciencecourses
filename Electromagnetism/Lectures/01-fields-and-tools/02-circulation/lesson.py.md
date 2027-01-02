# 1.2 Along a path: line integrals and circulation

**Question.** Half of the laws contain a sum along a closed curve. What does it measure?

**You need:** 1.1. **You get:** the line integral and the circulation, computed.

## The idea

Cut a path into small steps $d\vec l$. At each one take the part of the field **along** the step, and add:

$$\int_C \vec F \cdot d\vec l \approx \sum_i \vec F(\vec r_{i+1/2}) \cdot (\vec r_{i+1} - \vec r_i) \tag{1}$$

If $\vec F$ is a force, this is the work. On a **closed** path it is the **circulation** $\oint_C \vec F\cdot d\vec l$: how much the field goes round.

A field that is the gradient of a potential, $\vec F = \nabla f$, gives $f(\text{end}) - f(\text{start})$: the path does not matter and the circulation is zero.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.LineIntegral(field, curve)` is sum (1). `Curves.Circle` and `Curves.Segment` give paths; `Curve<T>` takes any $\vec r(t)$.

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

Two fields and the unit circle: one goes round, one goes out.

```python
swirl = em.Fields.Linear((0, -1, 0), (1, 0, 0), (0, 0, 0))
out = em.Fields.Linear((1, 0, 0), (0, 1, 0), (0, 0, 0))
plt.figure(figsize=(10, 5))
t = np.linspace(0, 2 * np.pi, 241)
for i, (F, title) in enumerate(((swirl, 'swirl (-y, x)'), (out, 'outflow (x, y)'))):
    plt.subplot(1, 2, i + 1)
    arrows(F, 1.6, 11)
    plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
    frame(1.6)
    plt.title(title)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Circulation round circles of three radii.

```python
for radius in (0.5, 1.0, 2.0):
    circle = em.Curves.Circle((0, 0, 0), radius)
    s = em.VectorCalculus.LineIntegral(swirl, circle)
    o = em.VectorCalculus.LineIntegral(out, circle)
    print(f'radius {radius:g}: swirl {s:.3f} (2 pi r^2 = {2 * np.pi * radius * radius:.3f}), outflow {abs(o):.3f}')
```

```text
radius 0.5: swirl 1.571 (2 pi r^2 = 1.571), outflow 0.000
radius 1: swirl 6.283 (2 pi r^2 = 6.283), outflow 0.000
radius 2: swirl 25.133 (2 pi r^2 = 25.133), outflow 0.000
```

## Check

$(x,y) = \nabla\,\frac{x^2+y^2}{2}$, so from $(1,0)$ to $(0,2)$ any path gives $\frac{4-1}{2} = 1.5$.

```python
a = em.VectorCalculus.LineIntegral(out, em.Curves.Segment((1, 0, 0), (0, 2, 0)))
b = (em.VectorCalculus.LineIntegral(out, em.Curves.Segment((1, 0, 0), (0, 0, 0)))
     + em.VectorCalculus.LineIntegral(out, em.Curves.Segment((0, 0, 0), (0, 2, 0))))
print(f'straight {a:.3f}, through the origin {b:.3f}')
check(abs(a - 1.5) < 1e-6 and abs(b - 1.5) < 1e-6, 'the path does not matter')
```

```text
straight 1.500, through the origin 1.500
```

### Answer

The circulation measures how much the field runs along the loop. The swirl has circulation $2\pi r^2$, twice the area of the circle (1.5 explains the 2); the outflow has none, whatever the radius. Faraday's law and Ampère's law are statements about circulations, of $\vec E$ and of $\vec B$.

## Limits

The sum is an approximation: halving the step divides the error by about four on a smooth path. A corner or a field that blows up on the path needs more care.

## Exercises

1. What is the circulation of a constant field round any closed path?
2. What happens to the integral if the path is walked backwards?

### Solutions

1. Zero: a constant field is the gradient of $\vec F\cdot\vec r$.
2. It changes sign.

## Summary

- $\int_C \vec F\cdot d\vec l$ adds the part of the field along the path.
- Round a closed path it is the circulation.
- Gradient fields have zero circulation.
