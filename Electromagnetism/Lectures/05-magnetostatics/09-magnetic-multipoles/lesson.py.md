# 5.9 Magnetic multipoles at every order

**Question.** A pair of opposed coils has no magnetic dipole moment. What field does it make far away?

**You need:** 5.8, 3.5. **You get:** the magnetic moments $M_{lm}$ of any loop.

## The idea

Outside the sphere that holds the wire there is no current, so $\vec H=-\nabla\phi_m$ and $\phi_m$ obeys Laplace's equation:

$$\phi_m=\sum_{l\ge1,m}\frac{M_{lm}}{2l+1}\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}, \qquad M_{lm}=\frac{I}{l+1}\oint(\vec r\times d\vec l\,)\cdot\nabla\big(r^lY^*_{lm}\big) \tag{1}$$

There is no $l=0$ term: no magnetic charge. The term $l=1$ is the dipole $\vec m$; opposed coils start at $l=2$, and their field falls as $1/r^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticMultipoles.Moment(wire, I, l, m)` is $M_{lm}$, `Potential(wire, I, order)` the series for $\phi_m$ and `Field(wire, I, order)` the one for $\vec B=\mu_0\vec H$.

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

Two coils of 20 cm, 20 cm apart, with 1 A in opposite senses.

```python
upper = em.Curves.Circle(V(0, 0, 0.1), 0.2)
lower = em.Curves.Circle(V(0, 0, -0.1), 0.2)
for l in (1, 2, 4):
    total = em.MagneticMultipoles.Moment(upper, 1.0, l, 0)[0] + em.MagneticMultipoles.Moment(lower, -1.0, l, 0)[0]
    print(f'M_{l}0 = {0.0 if abs(total) < 1e-9 else total:.6f} A m^{l}')
point = V(0.5, 0.3, 1.5)
exact = em.Magnetostatics.BiotSavart(upper, 1.0, 400)(point) + em.Magnetostatics.BiotSavart(lower, -1.0, 400)(point)
series = em.MagneticMultipoles.Field(upper, 1.0, 6)(point) + em.MagneticMultipoles.Field(lower, -1.0, 6)(point)
print(f'Biot-Savart B = ({exact[0]:.3E}, {exact[1]:.3E}, {exact[2]:.3E}) T')
print(f'up to l = 6 B = ({series[0]:.3E}, {series[1]:.3E}, {series[2]:.3E}) T')
check(norm(exact - series) < 1e-3 * norm(exact), 'the series is the field')
```

```text
M_10 = 0.000000 A m^1
M_20 = 0.031706 A m^2
M_40 = -0.001702 A m^4
Biot-Savart B = (1.136E-09, 6.817E-10, 1.396E-09) T
up to l = 6 B = (1.136E-09, 6.817E-10, 1.396E-09) T
```

## The picture

The field on the axis: one coil, and the opposed pair.

```python
z = np.linspace(0.5, 3, 60)
one = em.Magnetostatics.BiotSavart(upper, 1.0)
back = em.Magnetostatics.BiotSavart(lower, -1.0)
plt.figure(figsize=(8, 4))
plt.plot(np.log10(z), np.log10([abs(one(V(0, 0, s))[2]) for s in z]), color=BLUE, linewidth=2, label='one coil (dipole)')
plt.plot(np.log10(z), np.log10([abs(one(V(0, 0, s))[2] + back(V(0, 0, s))[2]) for s in z]), color=ORANGE, linewidth=2, label='opposed pair (quadrupole)')
plt.xlabel('log10 of z (m)')
plt.ylabel('log10 of |B_z| (T)')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-008-1.png)

### Answer

A quadrupole field: $M_{10}$ cancels, $M_{20}$ does not, and $B$ falls as $1/r^4$ instead of $1/r^3$. It is how stray fields are kept small.

## Limits

The series holds outside the smallest sphere that contains the wire. Currents spread in a volume have the same moments with $\vec J\,dV$ in place of $I\,d\vec l$.

## Exercises

1. Why is there no $l=0$ term?
2. The two coils carry current in the same sense: which is the first moment?

### Solutions

1. $\nabla\cdot\vec B=0$: there are no magnetic charges.
2. The dipole, $l=1$, twice that of one coil.

## Summary

- Outside the sources $\vec H=-\nabla\phi_m$, expanded in spherical harmonics.
- The first moment that survives sets how fast the field falls.
