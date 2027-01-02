# 5.5 The vector potential

**Question.** B has no sources. Is there a potential for it, as V for E?

**You need:** 5.1, 1.7. **You get:** the field A with B = curl A.

## The idea

Since $\nabla\cdot\vec B=0$, one can write

$$\vec B=\nabla\times\vec A, \qquad \vec A(\vec r)=\frac{\mu_0I}{4\pi}\oint\frac{d\vec l'}{|\vec r-\vec r'|} \tag{1}$$

$\vec A$ is not unique: adding a gradient changes nothing (**gauge freedom**). With $\nabla\cdot\vec A=0$ Ampère's law becomes $\nabla^2\vec A=-\mu_0\vec J$, three Poisson equations. The flux of $\vec B$ through a surface is the circulation of $\vec A$ round its rim.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Magnetostatics.VectorPotential(wire, I)` is (1); `Fields.CurlOf(A)` is its curl; `Magnetostatics.BiotSavart` is the field computed directly; `Fields.Monopole(g)` is the potential of the last section.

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

$\vec A$ of a loop goes round the axis like the current.

```python
loop = em.Loops.About((0, 0, 0), 1.0, 2)
A = em.Magnetostatics.VectorPotential(loop, 1.0)
t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(6, 6))
arrows(A, 2, 12, BLUE)
plt.plot(np.cos(t), np.sin(t), color=ORANGE, linewidth=2)
frame(2)
plt.title('A of a loop, in its plane')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

The curl of $\vec A$ against Biot–Savart, and the flux through a disc of radius 0.5 m.

```python
B = em.Magnetostatics.BiotSavart(loop, 1.0)
curl = em.Fields.CurlOf(A)
for p in ((0, 0, 0), (0.3, 0.2, 0.5)):
    a, b = curl(p), B(p)
    print(f'curl A z = {a[2] * 1e9:.3f} nT, Biot-Savart {b[2] * 1e9:.3f} nT')
    check(norm(a - b) < 2e-9, 'B = curl A')
flux = em.VectorCalculus.Flux(B, em.Surfaces.Disc((0, 0, 0), 0.5), 40)
around = em.VectorCalculus.LineIntegral(A, em.Curves.Circle((0, 0, 0), 0.5), 400)
print(f'flux {flux * 1e9:.2f} nWb, circulation of A {around * 1e9:.2f} nWb')
check(abs(flux / around - 1) < 0.005, 'Stokes')
```

```text
curl A z = 628.247 nT, Biot-Savart 628.247 nT
curl A z = 445.855 nT, Biot-Savart 445.855 nT
flux 547.97 nWb, circulation of A 548.55 nWb
```

## A magnetic monopole

No one has found one, but it can be written down: a potential whose curl is $g\hat r/4\pi r^2$. It must be singular somewhere, here on the negative $z$ axis (Dirac's string): with a regular $\vec A$ everywhere the flux through a closed surface would be zero.

```python
g = 1
Bm = em.Fields.CurlOf(em.Fields.Monopole(g))
for p in (V(1, 0), V(0, 0, 2), V(0.6, 0, 0.8)):
    got = Bm(p)
    expected = p * (g / (4 * np.pi * norm(p) ** 3))
    print(f'at ({p[0]:g}, {p[1]:g}, {p[2]:g}): curl A = ({got[0]:.5f}, {got[1]:.5f}, {got[2]:.5f})')
    check(norm(got - expected) < 1e-6, 'monopole field')
```

```text
at (1, 0, 0): curl A = (0.07958, 0.00000, -0.00000)
at (0, 0, 2): curl A = (0.00000, 0.00000, 0.01989)
at (0.6, 0, 0.8): curl A = (0.04775, 0.00000, 0.06366)
```

### Answer

Yes, a vector one: $\vec B=\nabla\times\vec A$, fixed only up to a gradient. It is often easier to compute than $\vec B$, and it is the object that survives in relativity and quantum theory.

## Limits

For currents that go to infinity (1) diverges and $\vec A$ must be chosen otherwise. A magnetic monopole would make a single regular $\vec A$ impossible.

## Exercises

1. A potential for a uniform field $B_0\hat z$?
2. Outside a long solenoid $\vec B=0$. Is $\vec A=0$?

### Solutions

1. $\tfrac12B_0(-y,x,0)$.
2. No: its circulation round the solenoid equals the flux inside.

## Summary

- $\vec B=\nabla\times\vec A$ because $\nabla\cdot\vec B=0$.
- Flux of $\vec B$ = circulation of $\vec A$.
