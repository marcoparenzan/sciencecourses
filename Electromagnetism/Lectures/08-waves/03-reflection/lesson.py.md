# 8.3 Reflection at an interface

**Question.** How much of a wave is reflected where the material changes?

**You need:** 4.2, 8.1. **You get:** the Fresnel coefficients at normal incidence, seen in a simulation.

## The idea

In a material with $\varepsilon_r$ the speed is $c/n$, $n=\sqrt{\varepsilon_r}$, and $B = nE/c$. At an interface the tangential $E$ and $H$ are continuous (4.2). For an incident amplitude 1, reflected $r$, transmitted $t$: $1+r=t$ and $n_1(1-r) = n_2t$, hence

$$r = \frac{n_1-n_2}{n_1+n_2},\qquad t = \frac{2n_1}{n_1+n_2} \tag{1}$$

The power fractions are $R=r^2$ and $T=(n_2/n_1)\,t^2$, with $R+T=1$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Yee` runs the pulse through the two materials; `Waves.Fresnel(0, n1, n2)` gives (1) at normal incidence.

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

A pulse meets, at cell 400, a material with $\varepsilon_r = 4$ ($n=2$).

```python
eps = np.where(np.arange(800) < 400, 1.0, 4.0)
before = em.Waves.Yee(eps, 0.5, 200, 200.0, 30.0)[0]
after = em.Waves.Yee(eps, 0.5, 800, 200.0, 30.0)[0]
plt.figure(figsize=(9, 4))
plt.plot(np.arange(800), before, color=GRAY, linewidth=2, label='before')
plt.plot(np.arange(800), after, color=BLUE, linewidth=2, label='after')
plt.plot([400, 400], [-0.5, 1.1], color=ORANGE, linewidth=2, linestyle='--', label='interface')
plt.xlabel('cell')
plt.ylabel('E')
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The amplitudes of the two pulses after the interface, against (1).

```python
rs, rp, ts, tp = em.Waves.Fresnel(0, 1, 2)
reflected, transmitted = after[:400].min(), after[400:].max()
print(f'reflected {reflected:.3f} (formula {rs[0]:.3f}), transmitted {transmitted:.3f} (formula {ts[0]:.3f})')
```

```text
reflected -0.334 (formula -0.333), transmitted 0.666 (formula 0.667)
```

## Check

Energy: $R+T=1$. And glass, $n=1.5$, reflects four per cent per face.

```python
for n2 in (1.5, 2.0):
    rs, rp, ts, tp = em.Waves.Fresnel(0, 1, n2)
    r, t = rs[0], ts[0]
    print(f'n = {n2:g}: R = {r * r:.3f}, T = {n2 * t * t:.3f}')
    check(abs(r * r + n2 * t * t - 1) < 1e-12, 'R + T = 1')
check(abs(reflected + 1 / 3) < 0.01 and abs(transmitted - 2 / 3) < 0.01, 'simulation')
```

```text
n = 1.5: R = 0.040, T = 0.960
n = 2: R = 0.111, T = 0.889
```

### Answer

A fraction $\big((n_1-n_2)/(n_1+n_2)\big)^2$ of the power. Going into the denser material the reflected pulse is inverted, and the transmitted one is smaller and shorter, because it travels more slowly. The same formulas, with impedances, describe a cable with a wrong termination.

## Limits

Normal incidence only. At an angle the result depends on the polarisation, and beyond a critical angle all is reflected.

## Exercises

1. $r$ when $n_1 = n_2$?
2. $R$ from water ($n=1.33$) into air?

### Solutions

1. Zero: no interface.
2. $(0.33/2.33)^2 \approx 0.020$, the same in both directions.

## Summary

- $r=(n_1-n_2)/(n_1+n_2)$.
- Boundary conditions decide what crosses.
