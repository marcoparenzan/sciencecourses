# 3.1 The method of images

**Question.** A charge near a metal plate draws charge to the surface. How can the field be found without knowing where that charge goes?

**You need:** 2.8. **You get:** images for a plane and a sphere, and why they are right.

## The idea

In the region outside the conductor the potential must satisfy Laplace's equation, have the given charge, and be zero on the conductor. **Uniqueness**: only one function does all three. So any trick that meets the conditions is the answer.

For a grounded plane, put a charge $-q$ in the mirror point. For a grounded sphere of radius $a$ and a charge at distance $d$, put

$$q' = -q\,\frac{a}{d}\quad\text{at distance}\quad \frac{a^2}{d} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.PlaneImage` and `SphereImage` return the image charge; `Electrostatics` sums the two.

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

```python
real = (1e-9, 0, 1, 0)
image = em.BoundaryValues.PlaneImage(real)
E = em.Electrostatics.FieldOf([real, image])
plt.figure(figsize=(7, 7))
for k in range(16):
    field_line(E, 0.1 * np.cos((k + 0.5) * np.pi / 8), 1 + 0.1 * np.sin((k + 0.5) * np.pi / 8), 3)
plt.plot([-3, 3], [0, 0], color=ORANGE, linewidth=3)
dot2(0, 1)
plt.xlim(-3, 3)
plt.ylim(0, 3)
plt.gca().set_aspect('equal')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## The induced charge

On the plane $\sigma=\varepsilon_0E_y$. Its total must be $-q$, and the charge is pulled with the force of the image.

```python
rho = np.concatenate([np.linspace(0, 5, 2001), np.linspace(5, 200, 4001)[1:]])
mid, width = (rho[1:] + rho[:-1]) / 2, np.diff(rho)
values = E(np.stack([mid, mid * 0, mid * 0], axis=-1))[:, 1]
total = np.sum(EPS0 * values * 2 * np.pi * mid * width)
force = em.Electrostatics.Force(real, image)
print(f'induced charge within 200 m {total * 1e9:.3f} nC')
print(f'force on the charge {force[1] * 1e9:.3f} nN (towards the plate)')
check(abs(total / 1e-9 + 1) < 0.01, 'total induced charge')
```

```text
induced charge within 200 m -0.995 nC
force on the charge -2.247 nN (towards the plate)
```

## The sphere

With (1) the potential is zero on the whole sphere.

```python
outside = (1e-9, 2, 0, 0)
inner = em.BoundaryValues.SphereImage(outside, 1.0)
print(f'image {inner[0] * 1e9:g} nC at x = {inner[1]:g}')
potential = em.Fields.PotentialOf([outside, inner])
for angle in (0, 1, 2, 3):
    check(abs(potential(V(np.cos(angle), np.sin(angle)))) < 1e-9, 'zero on the sphere')
print('V = 0 at four points of the sphere')
```

```text
image -0.5 nC at x = 0.5
V = 0 at four points of the sphere
```

### Answer

Replace the conductor by fictitious charges placed where the field is not wanted, so that the surface stays at zero potential. Uniqueness guarantees that the field outside is the true one.

## Limits

Images exist only for simple shapes. Below the plane the computed field is meaningless: there the true field is zero.

## Exercises

1. A charge between two perpendicular grounded planes: how many images?
2. What does $q'$ become when $d$ is just above $a$?

### Solutions

1. Three.
2. About $-q$, just below the surface: the sphere looks like a plane.

## Summary

- Uniqueness: a potential with the right sources and boundary values is the solution.
- Plane: mirror charge. Sphere: $-qa/d$ at $a^2/d$.
