# 4.2 At an interface: boundary conditions

**Question.** What happens to the fields where one material meets another?

**You need:** 1.4, 1.5, 2.3. **You get:** the four boundary conditions, checked with image charges.

## The idea

In materials use $\vec D = \varepsilon_0\varepsilon_r\vec E$ and $\vec H = \vec B/\mu_0\mu_r$. Apply the four laws to a flat box and a flat loop across the surface, with $\hat n$ from side 1 to side 2:

$$\hat n\cdot(\vec D_2-\vec D_1)=\rho_s,\quad\hat n\cdot(\vec B_2-\vec B_1)=0,\quad\hat n\times(\vec E_2-\vec E_1)=0,\quad\hat n\times(\vec H_2-\vec H_1)=\vec J_s \tag{1}$$

$\rho_s$ and $\vec J_s$ are the **free** surface charge and current. Between two insulators both are zero: tangential $E$ and normal $D$ are continuous, so field lines bend.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.ChargeAboveInterface(q, h, e1, e2)` is the exact field with its image charges, above and below.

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

A charge in air above a material with $\varepsilon_r = 4$. The exact field uses **image charges**: above, the charge plus an image below; below, a weakened charge at the original place.

```python
e1, e2 = 1, 4
E = em.Dielectrics.ChargeAboveInterface(1e-9, 1.0, e1, e2)
plt.figure(figsize=(7, 7))
for k in range(16):
    field_line(E, 0.08 * np.cos((k + 0.5) * np.pi / 8), 1 + 0.08 * np.sin((k + 0.5) * np.pi / 8), 3)
plt.plot([-3, 3], [0, 0], color=ORANGE, linewidth=2)
dot2(0, 1)
plt.text(-2.8, 0.15, 'eps 1')
plt.text(-2.8, -0.35, 'eps 4')
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Just above and just below three points of the surface.

```python
for x in (0.5, 1.0, 2.0):
    up = E(V(x, 1e-12))
    down = E(V(x, -1e-12))
    print(f'x = {x:g}: Et {up[0]:.4f} | {down[0]:.4f}   eps En {e1 * up[1]:.4f} | {e2 * down[1]:.4f}')
```

```text
x = 0.5: Et 1.2862 | 1.2862   eps En -10.2895 | -10.2895
x = 1: Et 1.2710 | 1.2710   eps En -5.0841 | -5.0841
x = 2: Et 0.6431 | 0.6431   eps En -1.2862 | -1.2862
```

## Check

The refraction of the field lines: $\tan\theta_2/\tan\theta_1 = \varepsilon_2/\varepsilon_1$, angles from the normal.

```python
above = E(V(1, 1e-12))
inside = E(V(1, -1e-12))
bend = (inside[0] / inside[1]) / (above[0] / above[1])
print(f'tan ratio {bend:.3f}, eps2 / eps1 = {e2 / e1:.3f}')
check(abs(bend - e2 / e1) < 1e-9, 'refraction of E')
```

```text
tan ratio 4.000, eps2 / eps1 = 4.000
```

### Answer

The tangential part of $\vec E$ and the normal part of $\vec D$ pass unchanged (with no free charge), so the normal part of $\vec E$ jumps and the lines bend away from the normal on the side of larger $\varepsilon$. The same conditions, applied to waves, give reflection and refraction (8.3).

## Limits

$\varepsilon_r$ is treated as a constant; real materials depend on frequency and sometimes on direction.

## Exercises

1. Field just inside a perfect conductor, and tangential field just outside?
2. $\vec B$ at the interface between two non magnetic materials without surface current?

### Solutions

1. Zero, and zero: $\vec E$ leaves a conductor at right angles.
2. Continuous, both components.

## Summary

- Normal $D$, normal $B$, tangential $E$ and $H$: continuous without free surface charge or current.
- Field lines refract.
