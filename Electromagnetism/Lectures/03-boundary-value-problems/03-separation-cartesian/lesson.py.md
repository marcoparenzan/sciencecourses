# 3.3 Separation of variables: the slot

**Question.** Two grounded plates and an end held at a voltage: can the potential between them be written as a formula?

**You need:** 3.2, Fourier series. **You get:** the method of separation of variables.

## The idea

Take $V(0,y)=V_0$, $V(x,0)=V(x,a)=0$, and $V\to0$ for large $x$. Look for solutions $X(x)Y(y)$ of Laplace's equation: $X''/X=-Y''/Y=k^2$. The walls force $k=n\pi/a$, infinity forces the falling exponential. A sum of them can fit the end:

$$V=\frac{4V_0}{\pi}\sum_{n\ \text{odd}}\frac1n\,e^{-n\pi x/a}\sin\frac{n\pi y}{a} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.Slot(x, y, a, V0, terms)` is (1) cut at a number of terms.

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

The potential along the end, with more and more terms.

```python
y = np.linspace(0, 1, 401)
plt.figure(figsize=(8, 4))
for terms, color in ((1, BLUE), (5, GREEN), (40, ORANGE)):
    plt.plot(y, [em.BoundaryValues.Slot(0, s, 1.0, 1.0, terms) for s in y], color=color, linewidth=2, label=f'{terms} terms')
plt.xlabel('y / a')
plt.ylabel('V / V0 at x = 0')
plt.legend(loc='lower center')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Down the slot one term is soon enough.

```python
for x in (0.1, 0.5, 1.0):
    print(f'x = {x} a: 1 term {em.BoundaryValues.Slot(x, 0.5, 1.0, 1.0, 1):.5f}, 40 terms {em.BoundaryValues.Slot(x, 0.5, 1.0, 1.0, 40):.5f}')
```

```text
x = 0.1 a: 1 term 0.92998, 40 terms 0.80321
x = 0.5 a: 1 term 0.26468, 40 terms 0.26096
x = 1.0 a: 1 term 0.05502, 40 terms 0.05499
```

## Check

The series has a closed form, $V=\frac{2V_0}{\pi}\arctan\frac{\sin(\pi y/a)}{\sinh(\pi x/a)}$.

```python
series = em.BoundaryValues.Slot(0.3, 0.4, 1.0, 1.0, 200)
closed = 2 / np.pi * np.arctan(np.sin(0.4 * np.pi) / np.sinh(0.3 * np.pi))
print(f'series {series:.7f}, closed form {closed:.7f}')
check(abs(series - closed) < 1e-9, 'closed form')
```

```text
series 0.4572113, closed form 0.4572113
```

### Answer

Yes: products of one-variable solutions, each meeting the walls, added with Fourier coefficients to meet the last side.

## Limits

At the corners the boundary value jumps and the series overshoots (Gibbs). The method needs boundaries that are coordinate surfaces.

## Exercises

1. Why does the $n=3$ term matter less at large $x$ than $n=1$?
2. What changes if the end is held at $V_0\sin(\pi y/a)$?

### Solutions

1. It decays three times faster.
2. Only the first term survives, with coefficient $V_0$.

## Summary

- Separate, impose the simple boundaries, expand the last one.
- Fine details on a boundary die out fast away from it.
