# 1.4 Divergence: what is born at a point

**Question.** The flux out of a closed surface is a fact about the whole surface. Is there a local version?

**You need:** 1.3. **You get:** the divergence and the divergence theorem.

## The idea

Take a very small volume round a point. The flux out of it, **per unit volume**, is the **divergence**:

$$\nabla\cdot\vec F = \lim_{V\to 0}\frac{1}{V}\oint_{\partial V}\vec F\cdot d\vec A = \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z} \tag{1}$$

Positive: a source. Negative: a sink. Zero: what enters leaves.

Adding small volumes, the inner faces cancel in pairs and only the outer surface remains. This is the **divergence theorem**:

$$\oint_{\partial V}\vec F\cdot d\vec A = \int_V \nabla\cdot\vec F\,dV \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Divergence(field, point)` uses (1) with central differences; `VectorCalculus.Flux` over `Surfaces.Cube` and `VectorCalculus.VolumeIntegral` are the two sides of (2).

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

The field $\vec F = (x^2, 0, 0)$ grows with $x$: more leaves a small box than enters it.

```python
F = em.Fields.Square()
x = np.linspace(0, 2, 101)
plt.figure(figsize=(7, 4))
plt.plot(x, x ** 2, color=BLUE, linewidth=2, label='F_x = x^2')
plt.plot(x, [em.VectorCalculus.Divergence(F, (v, 0, 0)) for v in x], color=ORANGE, linewidth=2, label='divergence = 2x')
plt.xlabel('x')
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Flux out of a small sphere round $(1,0,0)$, divided by its volume, as the sphere shrinks.

```python
for radius in (0.5, 0.1, 0.01):
    volume = 4 * np.pi * radius ** 3 / 3
    print(f'radius {radius:4g}: flux / volume = {em.VectorCalculus.Flux(F, em.Surfaces.Sphere((1, 0, 0), radius)) / volume:.3f}')
print(f'derivative at the point: {em.VectorCalculus.Divergence(F, (1, 0, 0)):.3f}')
```

```text
radius  0.5: flux / volume = 2.000
radius  0.1: flux / volume = 2.000
radius 0.01: flux / volume = 2.000
derivative at the point: 2.000
```

## Check

The theorem on the cube $[0,1]^3$ for $\vec F=(x^2,0,0)$: only the faces $x=0$ and $x=1$ count, and $\int 2x\,dV = 1$.

```python
surface = em.VectorCalculus.Flux(F, em.Surfaces.Cube((0.5, 0.5, 0.5), 0.5))
n = 40
inside = sum(em.VectorCalculus.Divergence(F, ((i + 0.5) / n, 0.5, 0.5)) for i in range(n)) / n
print(f'flux {surface:.3f}, volume integral {inside:.3f}')
check(abs(surface - inside) < 1e-6, 'divergence theorem')
```

```text
flux 1.000, volume integral 1.000
```

### Answer

The local version of the flux is the divergence: flux per unit volume, computed with three derivatives. The divergence theorem turns every law about a closed surface into a law at each point, and back.

## Limits

The limit needs a field with derivatives. At a point charge the field is not defined: the divergence is zero around it, and all the flux comes from the point itself (2.3).

## Exercises

1. Divergence of $(x,y,z)$?
2. Divergence of $(-y,x,0)$?

### Solutions

1. 3.
2. 0: it only goes round.

## Summary

- $\nabla\cdot\vec F$ is the flux out per unit volume.
- Divergence theorem: surface flux equals the sum of the divergence inside.
