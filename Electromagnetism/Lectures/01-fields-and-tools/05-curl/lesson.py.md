# 1.5 Curl: how much a field turns

**Question.** The circulation is a fact about a whole loop. Is there a local version?

**You need:** 1.2, 1.4. **You get:** the curl and Stokes' theorem.

## The idea

Take a very small loop of area $A$ with normal $\hat n$. The circulation **per unit area** is the component of the **curl** along $\hat n$:

$$(\nabla\times\vec F)\cdot\hat n = \lim_{A\to 0}\frac1A\oint_{\partial A}\vec F\cdot d\vec l \tag{1}$$

$$\nabla\times\vec F = \Big(\partial_yF_z-\partial_zF_y,\;\partial_zF_x-\partial_xF_z,\;\partial_xF_y-\partial_yF_x\Big) \tag{2}$$

Adding small loops, the inner sides cancel and only the rim remains: **Stokes' theorem**

$$\oint_{\partial S}\vec F\cdot d\vec l = \int_S(\nabla\times\vec F)\cdot d\vec A \tag{3}$$

The direction of the rim and the normal follow the right hand rule.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Curl(field, point)` is (2); `Surfaces.Dome` with `Curves.Circle` are the two sides of Stokes\' theorem (3).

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

A shear flow, $\vec F = (y, 0)$: nothing goes visibly round, yet a small paddle wheel would turn.

```python
shear = em.Fields.Linear((0, 1, 0), (0, 0, 0), (0, 0, 0))
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
for k in range(-5, 6):
    if k != 0:
        plt.quiver([-0.5], [0.3 * k], [0.5 * 0.3 * k], [0], angles='xy', scale_units='xy', scale=1, color=GRAY)
plt.plot(0.4 * np.cos(t), 0.4 * np.sin(t), color=ORANGE, linewidth=2)
frame(1.8)
plt.title('shear (y, 0) and a loop')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Circulation over area for shrinking loops, then the derivative formula.

```python
for radius in (0.5, 0.1, 0.01):
    ratio = em.VectorCalculus.LineIntegral(shear, em.Curves.Circle((0.3, 0.2, 0), radius)) / (np.pi * radius ** 2)
    print(f'radius {radius:4g}: circulation / area = {ratio:.3f}')
c = em.VectorCalculus.Curl(shear, (0.3, 0.2, 0))
print(f'z component of the curl: {c[2]:.3f}')
```

```text
radius  0.5: circulation / area = -1.000
radius  0.1: circulation / area = -1.000
radius 0.01: circulation / area = -1.000
z component of the curl: -1.000
```

## Check

Stokes on a **curved** surface: the upper half sphere has the unit circle as its rim. The field is $(-y, x, z)$.

```python
G = em.Fields.Linear((0, -1, 0), (1, 0, 0), (0, 0, 1))
rim = em.VectorCalculus.LineIntegral(G, em.Curves.Circle((0, 0, 0), 1.0))
dome = em.VectorCalculus.Flux(em.Fields.CurlOf(G), em.Surfaces.Dome((0, 0, 0), 1.0), 60)
print(f'round the rim {rim:.3f}, through the dome {dome:.3f}')
check(abs(rim - dome) < 0.01, 'Stokes')
```

```text
round the rim 6.283, through the dome 6.281
```

### Answer

The local version of the circulation is the curl: circulation per unit area, a vector along the axis of rotation. The shear has curl $-1$: a field can turn locally without any closed line. Stokes' theorem lets the same law be written on a loop or at a point, and it does not matter which surface spans the loop.

## Limits

Curl and divergence need derivatives, which magnify noise in measured data. The integral forms are steadier.

## Exercises

1. Curl of $(x,y,z)$?
2. Why is $\nabla\cdot(\nabla\times\vec F)=0$?

### Solutions

1. Zero.
2. By (3), the flux of a curl through a closed surface is the circulation round an empty rim.

## Summary

- $\nabla\times\vec F$ is the circulation per unit area.
- Stokes: circulation round the rim equals the flux of the curl.
