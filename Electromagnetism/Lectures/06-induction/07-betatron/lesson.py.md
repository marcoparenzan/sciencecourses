# 6.7 The betatron

**Question.** A changing magnetic flux makes a circular electric field. Can it accelerate electrons while the same field keeps them on a fixed circle?

**You need:** 6.2, 7.4. **You get:** the two-to-one condition.

## The idea

On a circle of radius $R$ the induced field is $E=\dfrac{1}{2\pi R}\dfrac{d\Phi}{dt}$, so the momentum grows as $p=e\,\Delta\Phi/2\pi R$. To stay on the circle one needs $p=eB_{orbit}R$. Both hold when

$$B_{orbit}=\tfrac12\,\bar B_{inside} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.BetatronMomentum(e, B, R)` is $eBR$; `Induction.InducedField` is $E$; `ChargeDynamics.Boris` moves the charge.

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

## Compute

Dimensionless units, $e=m=1$, $R=1$. The field at the orbit grows from 1 at a rate $b'$, the mean field inside at the rate $2b'$ (condition 1), or equal to $b'$ (condition broken).

```python
def run(ratio, steps=20000):
    rate, dt = 0.02, 0.01
    r, v = V(1, 0), V(0, -1)
    xs, ys = np.zeros(steps), np.zeros(steps)
    for i in range(steps):
        e = em.Induction.InducedField(ratio * rate, 10.0, r)
        r, v = em.ChargeDynamics.Boris(r, v, e, (0, 0, 1 + rate * i * dt), 1.0, dt)
        xs[i], ys[i] = r[0], r[1]
    return xs, ys, norm(r)

good = run(2)
bad = run(1)
plt.figure(figsize=(6, 6))
plt.plot(bad[0], bad[1], color=ORANGE, linewidth=1, label='1 : 1')
plt.plot(good[0], good[1], color=BLUE, linewidth=2, label='2 : 1')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
print(f'radius after 200 time units: 2:1 -> {good[2]:.3f}, 1:1 -> {bad[2]:.3f}')
check(abs(good[2] - 1) < 0.05 and abs(bad[2] - 1) > 0.2, 'betatron condition')
```

![Figure 1](lesson.py_images/cell-006-1.png)

```text
radius after 200 time units: 2:1 -> 1.000, 1:1 -> 0.447
```

### Answer

Yes, if the field on the orbit is half the mean field inside it. Then the electron gains momentum exactly as fast as the orbit needs.

## Limits

At speeds near $c$ the accelerated charge radiates (9.5), which limits the energy. Stability about the orbit needs a field that falls slowly with radius.

## Exercises

1. The momentum at $R=0.5$ m and $B=0.4$ T?
2. Why not accelerate for ever?

### Solutions

1. $eBR=3.2\times10^{-20}$ kg m/s.
2. The flux cannot grow without limit: iron saturates.

## Summary

- $dp/dt=eE$ from Faraday, $p=eBR$ from the orbit.
- Both together: $B_{orbit}=\bar B/2$.
