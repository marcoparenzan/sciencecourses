# 1.7 The delta function and Helmholtz's theorem

**Question.** Gauss's law says the divergence of a point charge's field is zero everywhere except where the charge is. Where is the flux made? And do divergence and curl fix a field?

**You need:** 1.4, 1.5. **You get:** the delta function, and why Maxwell gives two equations for each field.

## The idea

Away from the origin $\nabla\cdot(\hat r/r^2)=0$, yet the flux through every sphere around it is $4\pi$. All of it is made at one point:

$$\nabla\cdot\frac{\hat r}{r^2} = 4\pi\,\delta^3(\vec r), \qquad \nabla^2\frac1r = -4\pi\,\delta^3(\vec r) \tag{1}$$

$\delta^3$ is zero outside the origin and has integral 1. It is a limit: smooth the potential over a length $a$, take the Laplacian, and let $a\to0$.

**Helmholtz**: a field that vanishes at infinity is fixed by its divergence and its curl, and splits into

$$\vec F = -\nabla\phi + \nabla\times\vec A \tag{2}$$

This is why Maxwell's theory has a divergence **and** a curl equation for $\vec E$, and again for $\vec B$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Fields.Softened(a)` is $1/\sqrt{r^2+a^2}$; `VectorCalculus.Laplacian`, `Divergence` and `Curl` are the operators.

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

$-\nabla^2$ of the smoothed potential, divided by $4\pi$: higher and narrower as $a$ shrinks.

```python
def spike(a, x):
    return -em.VectorCalculus.Laplacian(em.Fields.Softened(a), (x, 0, 0), 1e-4) / (4 * np.pi)

r = np.linspace(0, 1.5, 151)
plt.figure(figsize=(8, 4))
for a, color in ((0.5, BLUE), (0.35, GREEN), (0.25, ORANGE)):
    plt.plot(r, [spike(a, x) for x in r], color=color, linewidth=2, label=f'a = {a:g}')
plt.xlabel('r')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The integral over space of each spike: $\int 4\pi r^2\,(\dots)\,dr$.

```python
for a in (0.5, 0.35, 0.25):
    h = 20.0 / 2000
    total = sum(spike(a, (i + 0.5) * h) * 4 * np.pi * ((i + 0.5) * h) ** 2 for i in range(2000)) * h
    print(f'a = {a:4g}: integral {total:.3f}')
    check(abs(total - 1) < 0.002, 'unit weight')
```

```text
a =  0.5: integral 0.999
a = 0.35: integral 1.000
a = 0.25: integral 1.000
```

## Check

$\vec F=(x-y,\,x+y,\,0)$ is the sum of a pure outflow (no curl) and a pure swirl (no divergence).

```python
out = em.Fields.Linear((1, 0, 0), (0, 1, 0), (0, 0, 0))
swirl = em.Fields.Linear((0, -1, 0), (1, 0, 0), (0, 0, 0))
at = (0.4, 0.7, 0)
print(f'outflow: div {em.VectorCalculus.Divergence(out, at):.3f}, curl z {abs(em.VectorCalculus.Curl(out, at)[2]):.3f}')
print(f'swirl:   div {abs(em.VectorCalculus.Divergence(swirl, at)):.3f}, curl z {em.VectorCalculus.Curl(swirl, at)[2]:.3f}')
total = em.Fields.Add(out, swirl)(at)
print(f'sum at (0.4, 0.7) = ({total[0]:.3f}, {total[1]:.3f})')
```

```text
outflow: div 2.000, curl z 0.000
swirl:   div 0.000, curl z 2.000
sum at (0.4, 0.7) = (-0.300, 1.100)
```

### Answer

At the point: the divergence of a point charge's field is a delta function of weight $q/\varepsilon_0$. And yes: with the field vanishing far away, divergence and curl fix it.

## Limits

The delta function means something only inside an integral. The two linear fields of the check do not vanish at infinity: their split is not unique, and it is shown only as an example of (2).

## Exercises

1. $\int f(x)\,\delta(x-2)\,dx=?$
2. A field has zero divergence and zero curl everywhere and vanishes at infinity. Which field?

### Solutions

1. $f(2)$.
2. The zero field.

## Summary

- $\nabla\cdot(\hat r/r^2)=4\pi\delta^3(\vec r)$: a point source.
- Divergence and curl together determine a field.
