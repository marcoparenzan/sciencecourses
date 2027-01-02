# 7.5 Crossed fields: drift and velocity selector

**Question.** A charge in an electric and a magnetic field at right angles goes sideways. Why?

**You need:** 7.4. **You get:** the E×B drift and the velocity selector.

## The idea

With uniform $\vec E\perp\vec B$, there is a velocity at which the two forces cancel:

$$\vec v_d = \frac{\vec E\times\vec B}{B^2},\qquad |v_d| = E/B \tag{1}$$

Any motion is that **drift** plus a circle. The drift is the same for all charges, of either sign and any mass. A charge entering with exactly $v = E/B$ goes straight: a **velocity selector**.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`ChargeDynamics.Orbit` follows the charge with the Boris step; `ChargeDynamics.Drift` is (1).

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

Units with $q/m=1$: $E = 0.5$ upwards, $B = 1$ out of the page. Three initial speeds.

```python
def path(v0):
    x, y, _ = em.ChargeDynamics.Orbit((0, 0, 0), (v0, 0, 0), (0, 0.5, 0), (0, 0, 1), 1.0, 2 * np.pi / 200, 600)
    return x, y

plt.figure(figsize=(10, 4))
for v0, color in ((0.0, BLUE), (0.5, GREEN), (1.0, ORANGE)):
    xs, ys = path(v0)
    plt.plot(xs, ys, color=color, linewidth=2, label=f'v0 = {v0:g}')
plt.gca().set_aspect('equal')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The mean velocity along $x$ over three turns, against $E/B = 0.5$.

```python
for v0 in (0.0, 0.5, 1.0):
    xs, ys = path(v0)
    print(f'v0 = {v0:g}: mean drift {xs[-1] / (3 * 2 * np.pi):.3f}, height {max(abs(ys.max()), abs(ys.min())):.3f}')
```

```text
v0 = 0: mean drift 0.500, height 1.000
v0 = 0.5: mean drift 0.500, height 0.000
v0 = 1: mean drift 0.500, height 1.000
```

## Check

A selector with $E = 10^5$ V/m and $B = 0.1$ T passes $10^6$ m/s: there the force is zero.

```python
force = em.ChargeDynamics.LorentzForce(1.0, (0, 1e5, 0), (1e6, 0, 0), (0, 0, 0.1))
print(f'force per coulomb at E/B: {norm(force):.3f} V/m')
drift = em.ChargeDynamics.Drift((0, 1e5, 0), (0, 0, 0.1))
print(f'E x B / B^2 = ({drift[0]:.0f}, {drift[1]:.0f}) m/s')
check(norm(force) < 1e-9 and abs(drift[0] - 1e6) < 1e-6, 'selector')
```

```text
force per coulomb at E/B: 0.000 V/m
E x B / B^2 = (1000000, 0) m/s
```

### Answer

Where the electric field speeds the charge up, its circle gets wider, where it slows it down, narrower: the circle does not close and moves sideways, at $E/B$. The same drift for ions and electrons moves whole plasmas.

## Limits

With $E > cB$ the drift would exceed the speed of light: then there is no drift frame and the charge keeps accelerating.

## Exercises

1. Does a negative charge drift the other way?
2. Speed selected by 300 V/m and 1 mT?

### Solutions

1. No: $q$ does not appear in (1).
2. $3\times10^5$ m/s.

## Summary

- Drift $\vec E\times\vec B/B^2$, independent of charge and mass.
- Straight path only at $v=E/B$.
