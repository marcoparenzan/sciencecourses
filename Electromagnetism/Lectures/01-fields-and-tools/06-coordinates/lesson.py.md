# 1.6 Cylindrical and spherical coordinates

**Question.** A wire has a symmetry axis, a point charge a centre. Which coordinates make their fields simple?

**You need:** 1.3, 1.5. **You get:** two coordinate systems and their area and volume elements.

## The idea

**Cylindrical** $(\rho,\varphi,z)$: $x=\rho\cos\varphi$, $y=\rho\sin\varphi$. **Spherical** $(r,\theta,\varphi)$:

$$x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta \tag{1}$$

The small volume is not $dr\,d\theta\,d\varphi$: the sides of the box have lengths $dr$, $r\,d\theta$ and $r\sin\theta\,d\varphi$, so

$$dV = r^2\sin\theta\,dr\,d\theta\,d\varphi \qquad\text{(cylindrical: } \rho\,d\rho\,d\varphi\,dz\text{)} \tag{2}$$

A field with a symmetry has **one** component in the right coordinates: the field of a point charge is along $\hat r$, that of a long wire along $\hat\varphi$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Coordinates.ToSpherical`, `FromSpherical`, `ToCylindrical`, `FromCylindrical` are (1); `Coordinates.SphericalComponents` projects a vector on $\hat r,\hat\theta,\hat\varphi$.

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

One point, the two systems.

```python
p = V(1, 2, 2)
r, theta, phi = em.Coordinates.ToSpherical(p)
rho, phi2, z = em.Coordinates.ToCylindrical(p)
print(f'spherical   r = {r:.3f}, theta = {theta:.3f}, phi = {phi:.3f}')
print(f'cylindrical rho = {rho:.3f}, phi = {phi2:.3f}, z = {z:.3f}')
```

```text
spherical   r = 3.000, theta = 0.841, phi = 1.107
cylindrical rho = 2.236, phi = 1.107, z = 2.000
```

The field of a charge at the origin has only a radial component, whatever the point.

```python
E = em.Electrostatics.FieldOf([(1e-9, 0, 0, 0)])
parts = em.Coordinates.SphericalComponents(E(p), p)
print(f'radial {parts[0]:.3f}, theta {abs(parts[1]):.3f}, phi {abs(parts[2]):.3f} V/m')
```

```text
radial 0.999, theta 0.000, phi 0.000 V/m
```

## Check

Sum (2) over $r\le 2$: it must give the volume of the ball.

```python
n = 200
dr, dt = 2.0 / n, np.pi / n
ri = (np.arange(n) + 0.5) * dr
tj = (np.arange(n) + 0.5) * dt
volume = np.sum(ri ** 2) * np.sum(np.sin(tj)) * dr * dt * 2 * np.pi
print(f'sum {volume:.3f}, 4 pi R^3 / 3 = {32 * np.pi / 3:.3f}')
check(abs(volume - 32 * np.pi / 3) < 0.01, 'volume of a ball')
```

```text
sum 33.510, 4 pi R^3 / 3 = 33.510
```

### Answer

Spherical coordinates for a centre, cylindrical for an axis. The field then has one component and depends on one variable; the price is the factor $r^2\sin\theta$ or $\rho$ in every integral.

## Limits

The unit vectors $\hat r,\hat\theta,\hat\varphi$ change from point to point, so the divergence and the curl are not the plain derivatives of the components. This course computes them in $x,y,z$.

## Exercises

1. What is the area element on a sphere of radius $R$?
2. At which points is $\varphi$ undefined?

### Solutions

1. $R^2\sin\theta\,d\theta\,d\varphi$.
2. On the $z$ axis.

## Summary

- Choose coordinates that follow the symmetry.
- $dV=r^2\sin\theta\,dr\,d\theta\,d\varphi$, or $\rho\,d\rho\,d\varphi\,dz$.
