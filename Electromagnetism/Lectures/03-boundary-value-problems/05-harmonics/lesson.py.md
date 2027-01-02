# 3.5 Spherical harmonics: no symmetry asked

**Question.** Charges scattered at random have no axis. How is their potential expanded then?

**You need:** 3.4, 2.6. **You get:** the functions $Y_{lm}$ and the multipole moments $q_{lm}$.

## The idea

Without axial symmetry the angles $\theta$ and $\phi$ separate together into the **spherical harmonics**

$$Y_{lm}(\theta,\phi)=\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\,P_l^m(\cos\theta)\,e^{im\phi}, \qquad \oint Y_{lm}Y^*_{l'm'}\,d\Omega=\delta_{ll'}\delta_{mm'} \tag{1}$$

Outside all the charges

$$V=\frac{1}{\varepsilon_0}\sum_{l,m}\frac{q_{lm}}{2l+1}\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}, \qquad q_{lm}=\sum_i q_i\,r_i^l\,Y^*_{lm}(\theta_i,\phi_i) \tag{2}$$

Inside a sphere held at any $V(\theta,\phi)$ the same functions are used with $(r/R)^l$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Harmonics.Y(l, m, θ, φ)` returns (real, imaginary); `Moment(charges, l, m)` is $q_{lm}$, `Potential(charges, p, order)` is (2), and `InsideSphere(surface, R, r, θ, φ, order)` solves the interior problem.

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

Three charges with no symmetry, and a far point.

```python
charges = [(1e-9, 0.1, 0.2, -0.1), (-2e-9, -0.15, 0, 0.1), (1.5e-9, 0, -0.2, 0.05)]
point = V(0.9, -0.6, 0.7)
exact = em.Electrostatics.Potential(charges, point)
orders = list(range(9))
error = [abs(em.Harmonics.Potential(charges, point, L) - exact) for L in orders]
for L in (0, 1, 2, 4, 8):
    print(f'up to l = {L}: V = {em.Harmonics.Potential(charges, point, L):.6f} V   (exact {exact:.6f} V)')
check(error[8] < 1e-4 * abs(exact), 'the series converges')
```

```text
up to l = 0: V = 3.487847 V   (exact 4.595759 V)
up to l = 1: V = 4.590931 V   (exact 4.595759 V)
up to l = 2: V = 4.610217 V   (exact 4.595759 V)
up to l = 4: V = 4.596116 V   (exact 4.595759 V)
up to l = 8: V = 4.595759 V   (exact 4.595759 V)
```

## The picture

On the whole each order divides the error by about the ratio of the distance to the size of the charges; a single order can do better or worse, as $l=1$ does here.

```python
plt.figure(figsize=(8, 4))
plt.plot(orders, np.log10(error), color=BLUE, linewidth=2)
plt.xlabel('highest l')
plt.ylabel('log10 of the error (V)')
plt.show()
```

![Figure 1](lesson.py_images/cell-008-1.png)

## A sphere with no axis

The surface of a sphere of radius 2 is held at $V=xy+z$, a harmonic function: inside, the potential is $xy+z$ itself.

```python
def surface(theta, phi):
    s = em.Coordinates.FromSpherical(2.0, theta, phi)
    return s[0] * s[1] + s[2]

inside = em.Coordinates.FromSpherical(1.1, 0.8, 2.3)
series = em.Harmonics.InsideSphere(surface, 2.0, 1.1, 0.8, 2.3, 3, 40)
print(f'series {series:.4f} V, x y + z = {inside[0] * inside[1] + inside[2]:.4f} V')
check(abs(series - (inside[0] * inside[1] + inside[2])) < 5e-3, 'inside the sphere')
```

```text
series 0.4575 V, x y + z = 0.4570 V
```

### Answer

With $Y_{lm}$: one number $q_{lm}$ for every pair, $2l+1$ of them at order $l$ (1 charge, 3 dipole components, 5 quadrupole ones).

## Limits

Equation (2) holds outside the smallest sphere that contains the charges. The moments above the first that does not vanish depend on the origin.

## Exercises

1. How many independent moments has order $l=3$?
2. Which $q_{1m}$ vanish for a dipole along $z$?

### Solutions

1. $2l+1=7$.
2. $q_{1,\pm1}$; only $q_{10}$ is left.

## Summary

- $Y_{lm}$ are the angular parts of the solutions of Laplace's equation.
- $q_{lm}$ measure the charges; $1/r^{l+1}$ orders them.
