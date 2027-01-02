# 2.3 Gauss's law for electricity

**Question.** What is the flux of the electric field through a closed surface that surrounds charges?

**You need:** 1.3, 1.4, 2.1. **You get:** Gauss's law, checked on several surfaces.

## The idea

$$\oint_S \vec E\cdot d\vec A = \frac{q_{\text{inside}}}{\varepsilon_0}\qquad\Longleftrightarrow\qquad \nabla\cdot\vec E = \frac{\rho}{\varepsilon_0} \tag{1}$$

Only the charge **inside** counts: not where it is, not the shape of the surface. For one charge at the centre of a sphere it is Coulomb's law: $Kq/r^2 \times 4\pi r^2 = q/\varepsilon_0$. The area grows exactly as fast as the field falls, and that works only because the law is an **inverse square**.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

The left side of (1) is `VectorCalculus.Flux` over a closed surface: `Surfaces.Sphere` or the six faces of `Surfaces.Cube`.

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

A charge off centre, inside one circle and outside another.

```python
E = em.Electrostatics.FieldOf([(1e-9, 0.3, 0.2, 0)])
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(7, 6))
arrows(E, 3, 14)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
plt.plot(1.9 + 0.7 * np.cos(t), -1.4 + 0.7 * np.sin(t), color=GREEN, linewidth=2)
dot2(0.3, 0.2)
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The flux through three spheres. $q/\varepsilon_0$ for 1 nC:

```python
def out(x, radius):
    return em.VectorCalculus.Flux(E, em.Surfaces.Sphere((x, 0, 0), radius))

print(f'q / eps0        = {1e-9 / EPS0:.3f} V m')
print(f'radius 1        : {out(0, 1):.3f}')
print(f'radius 5        : {out(0, 5):.3f}')
print(f'not containing q: {abs(out(3, 1)):.3f}')
```

```text
q / eps0        = 112.941 V m
radius 1        : 112.922
radius 5        : 112.922
not containing q: 0.000
```

## Check

A cube instead of a sphere, face by face.

```python
cube = em.VectorCalculus.Flux(E, em.Surfaces.Cube((0, 0, 0), 1.0))
print(f'cube of side 2  : {cube:.3f}')
check(abs(cube - 1e-9 / EPS0) < 0.05, 'flux through the cube')
```

```text
cube of side 2  : 112.944
```

### Answer

The flux is the enclosed charge divided by $\varepsilon_0$, for any closed surface. A charge outside contributes nothing: what enters also leaves. The local form says that charge is where field lines are born ($+$) and die ($-$).

## Limits

Gauss's law is always true, but it gives the **field** only when symmetry fixes its direction and makes it constant on the surface (2.4).

## Exercises

1. Flux through a sphere holding $+3$ nC and $-3$ nC?
2. A charge sits at the centre of a cube. Flux through one face?

### Solutions

1. Zero, although the field on the sphere is not zero.
2. $q/6\varepsilon_0$, by symmetry.

## Summary

- $\oint\vec E\cdot d\vec A = q_{\text{inside}}/\varepsilon_0$.
- Locally, $\nabla\cdot\vec E = \rho/\varepsilon_0$.
