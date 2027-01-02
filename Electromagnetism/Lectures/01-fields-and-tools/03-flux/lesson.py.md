# 1.3 Through a surface: flux

**Question.** Gauss's laws speak of the flux through a closed surface. How is a flux computed?

**You need:** 1.1. **You get:** the flux through flat and curved surfaces.

## The idea

Flux counts how much of a field crosses a surface. Cut the surface into small pieces of area $dA$ with normal $\hat n$, take the part of the field **along the normal**, and add:

$$\Phi = \int_S \vec F\cdot d\vec A = \int_S \vec F\cdot\hat n\,dA \tag{1}$$

If $\vec F$ is the velocity of water, $\Phi$ is litres per second. A uniform field through a flat surface of area $A$ tilted by $\theta$ gives $\Phi = F A\cos\theta$. For a closed surface the normal points **out**.

With a surface $\vec s(u,v)$, the piece of area with its normal is $d\vec A = \partial_u\vec s \times \partial_v \vec s \; du\,dv$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Flux(field, surface)` is sum (1). `Surfaces` has spheres, discs, patches and cubes, all with the normal of $\partial_u\vec s\times\partial_v\vec s$.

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

The flux of a uniform field through a tilted square: only the shadow of the square across the field counts.

```python
plt.figure(figsize=(6, 5))
for k in range(-3, 4):
    plt.quiver([-1.6], [0.4 * k], [3.2], [0], angles='xy', scale_units='xy', scale=1, color=GRAY)
tilt = np.pi / 3
plt.plot([-np.sin(tilt), np.sin(tilt)], [-np.cos(tilt), np.cos(tilt)], color=BLUE, linewidth=3, label='surface')
plt.quiver([0], [0], [0.9 * np.cos(tilt)], [-0.9 * np.sin(tilt)], angles='xy', scale_units='xy', scale=1, color=ORANGE, label='normal')
frame(1.8)
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A field of strength 1 along $x$, a unit square tilted by several angles.

```python
uniform = em.Fields.Uniform((1, 0, 0))
for degrees in (0, 30, 60, 90):
    a = degrees * np.pi / 180
    square = em.Surfaces.Patch((0, 0, 0), (-np.sin(a), np.cos(a), 0), (0, 0, 1))
    phi = em.VectorCalculus.Flux(uniform, square)
    c = np.cos(a)
    print(f'angle {degrees:2}: flux {0 if abs(phi) < 1e-9 else phi:.3f}, cosine {0 if abs(c) < 1e-9 else c:.3f}')
```

```text
angle  0: flux 1.000, cosine 1.000
angle 30: flux 0.866, cosine 0.866
angle 60: flux 0.500, cosine 0.500
angle 90: flux 0.000, cosine 0.000
```

## Check

Through a **closed** sphere: the field $(x,y,z)$ is normal to it everywhere, so the flux is $r \cdot 4\pi r^2$. A uniform field enters on one side and leaves on the other.

```python
radial = em.Fields.Linear((1, 0, 0), (0, 1, 0), (0, 0, 1))
r = 1.5
ball = em.Surfaces.Sphere((0, 0, 0), r)
total, through = em.VectorCalculus.Flux(radial, ball), em.VectorCalculus.Flux(uniform, ball)
print(f'radial field {total:.2f}, expected {4 * np.pi * r ** 3:.2f}')
print(f'uniform field {abs(through):.3f}')
check(abs(total - 4 * np.pi * r ** 3) < 0.01 and abs(through) < 1e-6, 'flux through a sphere')
```

```text
radial field 42.40, expected 42.41
uniform field 0.000
```

### Answer

Flux is the sum of the normal component times area. Tilting the surface scales it by the cosine of the angle; through a closed surface, what enters counts negative and what leaves positive. A uniform field gives zero through any closed surface.

## Limits

An open surface has two sides, and the sign depends on which normal is chosen. Surfaces with corners are computed face by face.

## Exercises

1. Flux of the uniform field through a unit square parallel to it?
2. What is the flux of $(x,y,z)$ through a sphere of radius 2?

### Solutions

1. Zero.
2. $4\pi\cdot 2^3 = 32\pi$.

## Summary

- Flux adds the normal component over a surface.
- Closed surfaces use the outward normal.
- Net flux through a closed surface is what is produced inside (1.4).
