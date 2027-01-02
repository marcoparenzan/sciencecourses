# 3.6 Separation in polar coordinates: the cylinder

**Question.** A long metal rod is put across a uniform field. How does the field bend?

**You need:** 3.4. **You get:** the potential round a cylinder.

## The idea

In polar coordinates the separated solutions of Laplace's equation are $\ln\rho$ and $\rho^{\pm m}\cos m\varphi$. Far away the potential must be $-E_0\rho\cos\varphi$; on the rod it must be constant. Only $m=1$ is needed:

$$V=-E_0\left(\rho-\frac{a^2}{\rho}\right)\cos\varphi \tag{1}$$

At the top of the rod the field is $2E_0$, less than the $3E_0$ of a sphere.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.CylinderInField(E0, a, ρ, φ)` is (1); `Coordinates.ToCylindrical` turns a point into $(\rho,\varphi)$.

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

Equipotentials around a rod of radius 1.

```python
grid = np.linspace(-3, 3, 121)
X, Y = np.meshgrid(grid, grid)
Z = np.zeros_like(X)
for i in range(121):
    for j in range(121):
        rho, phi, _ = em.Coordinates.ToCylindrical((X[i, j], Y[i, j], 0))
        if rho >= 1:
            Z[i, j] = em.BoundaryValues.CylinderInField(1.0, 1.0, rho, phi)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(7, 7))
plt.contour(X, Y, Z, [-2.5, -2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2, 2.5], colors=BLUE)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=3)
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

The field at the surface, and the radial derivative.

```python
h = 1e-7
def Er(phi):
    return -(em.BoundaryValues.CylinderInField(1.0, 1.0, 1 + h, phi) - em.BoundaryValues.CylinderInField(1.0, 1.0, 1, phi)) / h

print(f'E / E0 at phi = 0: {Er(0):.3f}, at phi = 90 degrees: {abs(Er(np.pi / 2)):.3f}')
check(abs(Er(0) - 2) < 1e-4, 'twice the field')
```

```text
E / E0 at phi = 0: 2.000, at phi = 90 degrees: 0.000
```

### Answer

The rod carries an induced dipole per unit length; the field doubles on the sides facing the field and vanishes on the other two.

## Limits

An infinitely long rod: near the ends of a real one the field is stronger. Thin points concentrate it far more than a smooth cylinder.

## Exercises

1. Why is there no $\ln\rho$ term?
2. What is $\sigma$ on the surface?

### Solutions

1. The rod has no net charge.
2. $2\varepsilon_0E_0\cos\varphi$.

## Summary

- Polar separation: $\rho^{\pm m}\cos m\varphi$.
- A metal rod doubles a transverse field at its sides.
