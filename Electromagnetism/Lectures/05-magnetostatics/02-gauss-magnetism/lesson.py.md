# 5.2 Gauss's law for magnetism

**Question.** What is the flux of $\vec B$ through a closed surface?

**You need:** 2.3, 5.1. **You get:** the absence of magnetic charges, checked.

## The idea

$$\oint_S\vec B\cdot d\vec A = 0\qquad\Longleftrightarrow\qquad\nabla\cdot\vec B = 0 \tag{1}$$

for **every** closed surface. There is no magnetic charge: field lines of $\vec B$ do not start or end. Cutting a magnet gives two magnets, never a lonely north pole.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`VectorCalculus.Flux` of a `Magnetostatics.BiotSavart` field over closed and open surfaces; `VectorCalculus.Divergence` for the local form.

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

Side by side: the field of a charge, that leaves the circle, and of a current loop, that goes through it and back.

```python
E = em.Electrostatics.FieldOf([(1e-9, 0, 0, 0)])
B = em.Magnetostatics.BiotSavart(em.Loops.About((0, 0, 0), 0.5, 0), 1.0)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
arrows(E, 2, 12)
plt.plot(1.2 * np.cos(t), 1.2 * np.sin(t), color=ORANGE, linewidth=2)
dot2(0, 0)
frame(2)
plt.title('E of a charge')
plt.subplot(1, 2, 2)
arrows(B, 2, 12)
plt.plot(1.2 * np.cos(t), 1.2 * np.sin(t), color=ORANGE, linewidth=2)
dot2(0, 0.5)
dot2(0, -0.5)
frame(2)
plt.title('B of a loop')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Through a sphere of radius 1.2 m, and through an **open** disc across the loop.

```python
ball = em.Surfaces.Sphere((0, 0, 0), 1.2)
disc = em.Surfaces.DiscAbout((0, 0, 0), 0.3, 0)
print(f'E through the sphere: {em.VectorCalculus.Flux(E, ball):.3f} V m')
print(f'B through the sphere: {abs(em.VectorCalculus.Flux(B, ball)) * 1e9:.3f} nWb')
print(f'B through the disc  : {em.VectorCalculus.Flux(B, disc, 60) * 1e9:.3f} nWb')
```

```text
E through the sphere: 112.922 V m
B through the sphere: 0.000 nWb
B through the disc  : 417.794 nWb
```

## Check

The divergence is zero at every point away from the wire.

```python
for p in ((0, 0, 0), (0.4, 0.2, 0.1), (1.5, -1, 0.5)):
    check(abs(em.VectorCalculus.Divergence(B, p)) < 1e-6, 'div B = 0')
print('div B = 0 at three points')
```

```text
div B = 0 at three points
```

### Answer

Zero, always. Every line of $\vec B$ that leaves a volume also enters it. An open surface can have a flux (that is what Faraday's law uses), a closed one cannot.

## Limits

No magnetic monopole has been observed. If one were, (1) would get a source term like (1) of 2.3.

## Exercises

1. The flux of $\vec B$ through one end of a closed cylinder is $\Phi$. What leaves through the rest?
2. Can $\vec B = (x, 0, 0)$ be a magnetic field?

### Solutions

1. $-\Phi$.
2. No: its divergence is 1.

## Summary

- $\nabla\cdot\vec B=0$: no magnetic charges.
- All closed surfaces have zero magnetic flux.
