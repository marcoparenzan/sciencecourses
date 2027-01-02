# 2.2 Superposition and the dipole

**Question.** How is the field of several charges found, and what does a pair $+q$, $-q$ look like from far away?

**You need:** 2.1. **You get:** superposition and the field of a dipole.

## The idea

The fields of several charges **add**:

$$\vec E(\vec r) = \sum_i K q_i\,\frac{\vec r-\vec r_i}{|\vec r-\vec r_i|^3} \tag{1}$$

This is **superposition**, an experimental fact that makes the equations linear. Two charges $\pm q$ at a distance $d$ are a **dipole**, of moment $p = qd$. Far away ($r \gg d$) their fields almost cancel:

$$E_{\text{axis}} \approx \frac{2Kp}{r^3},\qquad E_{\text{side}}\approx\frac{Kp}{r^3} \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.FieldOf(charges...)` is the sum (1) as a field; `Electrostatics.DipoleField` is the ideal dipole.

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

$+1$ nC at $x=-0.5$ m, $-1$ nC at $x=+0.5$ m.

```python
E = em.Electrostatics.FieldOf([(1e-9, -0.5, 0, 0), (-1e-9, 0.5, 0, 0)])
plt.figure(figsize=(6, 6))
arrows(E, 2, 12)
for k in range(12):
    field_line(E, -0.5 + 0.1 * np.cos((k + 0.5) * np.pi / 6), 0.1 * np.sin((k + 0.5) * np.pi / 6), 2)
dot2(-0.5, 0, ORANGE)
dot2(0.5, 0, BLUE)
frame(2)
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The field far away, against the approximations (2). Here $p = 10^{-9}\cdot 1$ C m.

```python
moment = 1e-9
for r in (2, 10, 50):
    axis, side = norm(E(V(r, 0))), norm(E(V(0, r)))
    print(f'r = {r:2} m: axis {axis / (2 * K * moment / r ** 3):.4f}, side {side / (K * moment / r ** 3):.4f} of the approximation')
```

```text
r =  2 m: axis 1.1378, side 0.9131 of the approximation
r = 10 m: axis 1.0050, side 0.9963 of the approximation
r = 50 m: axis 1.0002, side 0.9999 of the approximation
```

## Check

Ten times further, the dipole field is a thousand times weaker.

```python
drop = norm(E(V(20, 0))) / norm(E(V(200, 0)))
print(f'ratio {drop:.1f}')
check(abs(drop - 1000) < 2, 'inverse cube')
```

```text
ratio 1001.2
```

### Answer

Add the fields of the single charges. A dipole seen from far away has a field that falls as $1/r^3$, twice as strong along its axis as to the side. Molecules such as water are dipoles: this is why neutral matter still interacts electrically.

## Limits

(2) is an approximation: at $r=2d$ it is off by more than ten per cent on the axis. Near the charges only the sum (1) is right.

## Exercises

1. Field at the midpoint of two equal charges $+q$?
2. In which direction does the dipole field point on the side axis?

### Solutions

1. Zero: the two fields cancel.
2. Opposite to the dipole moment (which points from $-q$ to $+q$).

## Summary

- Fields add.
- A dipole has $p=qd$ and a far field in $1/r^3$.
