# 3.4 Separation on a sphere: Legendre polynomials

**Question.** The surface of a sphere is held at a potential that depends on the angle. What is the potential inside?

**You need:** 3.3, 1.6. **You get:** Legendre polynomials and a conducting sphere in a field.

## The idea

With symmetry about an axis the separated solutions are $r^lP_l(\cos\theta)$ and $r^{-l-1}P_l(\cos\theta)$. Inside a sphere only the first are finite:

$$V(r,\theta)=\sum_l A_l\left(\frac rR\right)^l P_l(\cos\theta), \qquad A_l=\frac{2l+1}{2}\int_0^\pi V(R,\theta)P_l(\cos\theta)\sin\theta\,d\theta \tag{1}$$

The **Legendre polynomials** are $1, x, (3x^2-1)/2,\dots$ A grounded conducting sphere in a uniform field $E_0$ needs only $l=1$:

$$V=-E_0\left(r-\frac{a^3}{r^2}\right)\cos\theta \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.Legendre(l, x)`, `InsideSphere(surface, R, r, θ, terms)` for (1), `Hemispheres(V0)` for a surface of two halves, `SphereInField` for (2).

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
x = np.linspace(-1, 1, 201)
plt.figure(figsize=(8, 4))
for l, color in zip((1, 2, 3, 4), (BLUE, GREEN, ORANGE, PURPLE)):
    plt.plot(x, [em.BoundaryValues.Legendre(l, s) for s in x], color=color, linewidth=2, label=f'P{l}')
plt.xlabel('cos theta')
plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The upper half at $+1$ V, the lower at $-1$ V. Values on the axis.

```python
halves = em.BoundaryValues.Hemispheres(1.0)
for r in (0.1, 0.5, 0.9):
    print(f'r = {r} R: V = {em.BoundaryValues.InsideSphere(halves, 1.0, r, 0.0, 30):.4f} V')
centre = em.BoundaryValues.InsideSphere(halves, 1.0, 0.0, 0.0, 30)
check(abs(centre) < 1e-9, 'zero at the centre')
```

```text
r = 0.1 R: V = 0.1491 V
r = 0.5 R: V = 0.6584 V
r = 0.9 R: V = 0.9605 V
```

## The sphere in a field

From (2): the potential is zero on the surface and the radial field there is $3E_0\cos\theta$.

```python
a, e0, h = 0.1, 1000, 1e-7
for degrees in (0, 60, 90):
    t = degrees * np.pi / 180
    Er = -(em.BoundaryValues.SphereInField(e0, a, a + h, t) - em.BoundaryValues.SphereInField(e0, a, a, t)) / h
    print(f'theta {degrees:2}: E_r / E0 = {Er / e0:.3f}')
    check(abs(Er / e0 - 3 * np.cos(t)) < 1e-4, '3 cos theta')
```

```text
theta  0: E_r / E0 = 3.000
theta 60: E_r / E0 = 1.500
theta 90: E_r / E0 = 0.000
```

### Answer

A series of Legendre polynomials, with coefficients taken from the surface values. A metal sphere in a uniform field becomes a dipole and triples the field at its poles.

## Limits

Without symmetry about an axis one needs spherical harmonics. A jump on the surface makes the series converge slowly near $r=R$.

## Exercises

1. Why do only odd $l$ appear for the two halves?
2. What is the induced dipole moment in (2)?

### Solutions

1. The data is odd under $\theta\to\pi-\theta$.
2. $4\pi\varepsilon_0a^3E_0$.

## Summary

- Inside a sphere: $\sum A_l(r/R)^lP_l(\cos\theta)$.
- A conducting sphere in a field gets a field $3E_0$ at the poles.
