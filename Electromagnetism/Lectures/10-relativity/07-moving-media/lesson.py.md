# 10.7 Electrodynamics of moving matter

**Question.** Does light go faster through water that flows with it?

**You need:** 10.6, 4.1. **You get:** Minkowski's relations, Fresnel's drag and the field in a moving insulator.

## The idea

$\vec D=\varepsilon\vec E$ and $\vec B=\mu\vec H$ hold where the matter is at rest. Transforming back to the laboratory gives Minkowski's relations:

$$\vec D+\frac{\vec v\times\vec H}{c^2}=\varepsilon(\vec E+\vec v\times\vec B), \qquad \vec B-\frac{\vec v\times\vec E}{c^2}=\mu(\vec H-\vec v\times\vec D) \tag{1}$$

A wave along the motion travels at the relativistic sum of $c/n$ and $v$:

$$u=\frac{c/n+v}{1+v/(nc)}\simeq\frac cn+v\Big(1-\frac1{n^2}\Big) \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MovingMedia.Fields(E, B, v, εr, μr)` returns $D$ and $H$; `LightSpeed(n, v)` is (2), `DragCoefficient`, `WilsonField` and `Current` (Ohm in a moving conductor).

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

## Fizeau

Water, $n=1.33$, flowing at 5 m/s.

```python
n, v = 1.33, 5.0
with_, against = em.MovingMedia.LightSpeed(n, v), em.MovingMedia.LightSpeed(n, -v)
print(f'with the water minus against it: {with_ - against:.3f} m/s')
print(f'2 v (1 - 1/n^2) = {2 * v * em.MovingMedia.DragCoefficient(n):.3f} m/s, not 2 v = {2 * v:.3f} m/s')
check(abs(with_ - against - 2 * v * em.MovingMedia.DragCoefficient(n)) < 1e-6, "Fresnel's drag")
```

```text
with the water minus against it: 4.347 m/s
2 v (1 - 1/n^2) = 4.347 m/s, not 2 v = 10.000 m/s
```

## The same from Maxwell

A fast medium, $0.5c$. With $E$ along $y$ and $B=E/u$ along $z$, Maxwell without sources asks $H=uD$: Minkowski gives $D$ and $H$, and it holds for this $u$.

```python
fast = 0.5 * C0
u = em.MovingMedia.LightSpeed(1.5, fast)
D, H = em.MovingMedia.Fields(V(0, 1), V(0, 0, 1 / u), V(fast, 0), 2.25, 1.0)
print(f'u = {u / C0:.4f} c')
print(f'H_z = {H[2]:.6E},  u D_y = {u * D[1]:.6E}')
check(abs(H[2] / (u * D[1]) - 1) < 1e-9, 'a wave of the moving medium')
```

```text
u = 0.8750 c
H_z = 3.981628E-03,  u D_y = 3.981628E-03
```

## The picture

The speed of light along a moving medium, for three indices.

```python
beta = np.linspace(-0.99, 0.99, 200)
plt.figure(figsize=(8, 4))
for index, color in ((1.0, GRAY), (1.33, BLUE), (2.4, ORANGE)):
    plt.plot(beta, em.MovingMedia.LightSpeed(index, beta * C0) / C0, color=color, linewidth=2, label=f'n = {index}')
plt.xlabel('speed of the medium / c')
plt.ylabel('speed of light / c')
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-010-1.png)

## A moving insulator

A slab crossing a field at 30 m/s in 0.5 T (example values).

```python
for er, mr in ((1.0, 1.0), (5.0, 1.0), (5.0, 3.0)):
    print(f'eps_r = {er:g}, mu_r = {mr:g}: E = {em.MovingMedia.WilsonField(30.0, 0.5, er, mr):.3f} V/m (a conductor: {30 * 0.5:.3f})')
```

```text
eps_r = 1, mu_r = 1: E = 0.000 V/m (a conductor: 15.000)
eps_r = 5, mu_r = 1: E = 12.000 V/m (a conductor: 15.000)
eps_r = 5, mu_r = 3: E = 14.000 V/m (a conductor: 15.000)
```

### Answer

Yes, but only by the fraction $1-1/n^2$ of the speed of the water. Fizeau measured it before relativity explained it.

## Limits

Uniform motion, linear matter without dispersion. Rotating bodies need care with the non inertial frame; in a dispersive medium (2) gets a further term.

## Exercises

1. What is the drag coefficient of vacuum?
2. In which limit does an insulator behave like a moving conductor?

### Solutions

1. Zero: the vacuum has no rest frame.
2. $\varepsilon_r\to\infty$.

## Summary

- Constitutive laws hold in the rest frame of the matter.
- $u=(c/n+v)/(1+v/nc)$: partial drag.
- A moving insulator has $E=vB(1-1/\varepsilon_r\mu_r)$.
