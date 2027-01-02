# 7.1 Charge is conserved: the continuity equation

**Question.** Charge is neither created nor destroyed. How is that written for each point of space?

**You need:** 1.4. **You get:** the continuity equation and Kirchhoff's current law as its special case.

## The idea

$\rho$ is the charge per unit volume, $\vec J$ the current per unit area. The charge inside a volume changes only by what flows through its surface:

$$\frac{d}{dt}\int_V\rho\,dV = -\oint_{\partial V}\vec J\cdot d\vec A\qquad\Longleftrightarrow\qquad\frac{\partial\rho}{\partial t}+\nabla\cdot\vec J=0 \tag{1}$$

This is **local** conservation: charge cannot vanish here and appear far away, it must travel. At a node of a circuit, where no charge piles up, (1) says that the currents sum to zero: Kirchhoff's current law.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.Continuity(rho, J, p, t, dx, dt)` is the left side of (1) at a point; it is zero when charge is conserved.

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

A made-up cloud of charge on a line, moving to the right at 1 m/s and spreading: $\rho$ at three times.

```python
def rho(x, t):
    w = 0.5 + 0.2 * t
    return np.exp(-((x - t) / w) ** 2) / (w * np.sqrt(np.pi))

def J(x, t):
    return rho(x, t) * (1 + 0.2 * (x - t) / (0.5 + 0.2 * t))

x = np.linspace(-2, 6, 321)
plt.figure(figsize=(8, 4))
for k, color in enumerate((BLUE, ORANGE, GREEN)):
    plt.plot(x, rho(x, 1.5 * k), color=color, linewidth=2, label=f't = {1.5 * k:g} s')
plt.xlabel('x (m)')
plt.ylabel('charge per metre')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The total charge stays 1 C.

```python
def charge_between(a, b, t, n=4000):
    h = (b - a) / n
    return np.sum(rho(a + (np.arange(n) + 0.5) * h, t)) * h

for t in (0, 1.5, 3):
    print(f't = {t:g} s: total {charge_between(-8, 12, t):.6f} C')
```

```text
t = 0 s: total 1.000000 C
t = 1.5 s: total 1.000000 C
t = 3 s: total 1.000000 C
```

## Check

Between $x=0$ and $x=2$: the rate of change of the charge equals what enters at 0 minus what leaves at 2. And (1) holds at a point.

```python
t0, h = 1, 1e-4
rate = (charge_between(0, 2, t0 + h) - charge_between(0, 2, t0 - h)) / (2 * h)
net = J(0, t0) - J(2, t0)
local = (rho(1.3, t0 + h) - rho(1.3, t0 - h)) / (2 * h) + (J(1.3 + h, t0) - J(1.3 - h, t0)) / (2 * h)
print(f'rate of change {rate:.4f}, in minus out {net:.4f}')
print(f'drho/dt + dJ/dx at x = 1.3: {abs(local):.5f}')
check(abs(rate - net) < 1e-3 and abs(local) < 1e-5, 'continuity')
```

```text
rate of change -0.0598, in minus out -0.0598
drho/dt + dJ/dx at x = 1.3: 0.00000
```

### Answer

$\partial_t\rho + \nabla\cdot\vec J = 0$: where current flows out of a point, the charge there falls. It is not one of Maxwell's four equations, because it follows from them (7.2).

## Limits

$\rho$ and $\vec J$ are averages over many carriers. At the scale of single electrons they are sums of points.

## Exercises

1. Three wires meet at a node: 2 A and 3 A come in. What leaves by the third?
2. A steady current flows. What is $\nabla\cdot\vec J$?

### Solutions

1. 5 A.
2. Zero, since nothing changes in time.

## Summary

- $\partial_t\rho+\nabla\cdot\vec J=0$.
- Without accumulation: Kirchhoff's current law.
