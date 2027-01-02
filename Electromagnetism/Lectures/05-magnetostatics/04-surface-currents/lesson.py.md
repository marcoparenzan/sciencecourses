# 5.4 Where B jumps: currents on surfaces

**Question.** A charged ball spins. What is the field inside it, outside it, and across its skin?

**You need:** 5.3, 5.2. **You get:** the boundary conditions of $B$ and the field of a spinning charged sphere.

## The idea

Gauss's law for $\vec B$ and Ampère's law over a thin box and a thin loop give, across a surface carrying a current $\vec K$ per metre,

$$\vec B_{above}-\vec B_{below}=\mu_0\,\vec K\times\hat n \tag{1}$$

The normal component is continuous; the tangential one jumps. A sphere of surface charge $\sigma$ turning at $\omega$ has $\vec K=\sigma\,\vec\omega\times\vec r$, a uniform field $\tfrac23\mu_0\sigma\omega R$ inside, and outside the field of a dipole $m=\tfrac{4\pi}{3}\sigma\omega R^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`SurfaceCurrents.Jump(K, n)` is (1), `SheetField` the flat sheet, `SpinningSphere(σ, ω, R, p)` the field of the ball.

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

$B_z$ along the radius in the equatorial plane, for a sphere of radius 0.3 m.

```python
sigma, omega, R = 1e-6, 100, 0.3
x = np.linspace(0, 0.9, 400)
plt.figure(figsize=(8, 4))
plt.plot(x, [em.SurfaceCurrents.SpinningSphere(sigma, omega, R, V(s, 0))[2] for s in x], color=BLUE, linewidth=2)
plt.xlabel('distance from the axis (m)')
plt.ylabel('B_z (T)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check the jump

```python
n = em.Coordinates.FromSpherical(1.0, 1.1, 0.4)
K1 = np.cross(V(0, 0, sigma * omega), n * R)
jump = em.SurfaceCurrents.SpinningSphere(sigma, omega, R, n * (R + 1e-9)) - em.SurfaceCurrents.SpinningSphere(sigma, omega, R, n * (R - 1e-9))
expected = em.SurfaceCurrents.Jump(K1, n)
print(f'jump     {norm(jump):.4E} T')
print(f'mu0 |K|  {norm(expected):.4E} T')
print(f'normal component of the jump {np.dot(jump, n):.1E} T')
check(norm(jump - expected) < 1e-6 * norm(expected), 'the jump is mu0 K x n')
```

```text
jump     3.3598E-11 T
mu0 |K|  3.3598E-11 T
normal component of the jump -1.1E-19 T
```

## Against the sum of its rings

The ball is 120 current loops, each computed by Biot and Savart.

```python
at = V(0.4, 0.1, 0.25)
total = V(0, 0)
rings = 120
for i in range(rings):
    theta = (i + 0.5) * np.pi / rings
    current = sigma * omega * R * R * np.sin(theta) * np.pi / rings
    total = total + em.Magnetostatics.BiotSavart(em.Curves.Circle(V(0, 0, R * np.cos(theta)), R * np.sin(theta)), current)(at)
closed = em.SurfaceCurrents.SpinningSphere(sigma, omega, R, at)
print(f'rings  B = ({total[0]:.3E}, {total[1]:.3E}, {total[2]:.3E}) T')
print(f'dipole B = ({closed[0]:.3E}, {closed[1]:.3E}, {closed[2]:.3E}) T')
check(norm(total - closed) < 2e-3 * norm(closed), 'sum of rings')
```

```text
rings  B = (3.905E-12, 9.762E-13, -5.857E-13) T
dipole B = (3.905E-12, 9.763E-13, -5.858E-13) T
```

### Answer

Uniform inside, exactly a dipole outside; on the skin the tangential field jumps by $\mu_0K$.

## Limits

A current sheet of zero thickness is an idealisation: in a real conductor the jump is spread over the skin depth or the thickness of the layer.

## Exercises

1. What is the jump across a flat sheet carrying 5 A/m?
2. Two parallel sheets with opposite currents: where is the field?

### Solutions

1. $\mu_0\cdot5=6.3\ \mu$T.
2. Only between them, $\mu_0K$.

## Summary

- $B_\perp$ is continuous, $B_\parallel$ jumps by $\mu_0K$.
- A spinning charged sphere is a uniform magnet inside and a dipole outside.
