# 5.8 The magnetic scalar potential and shielding

**Question.** Electrostatics has a potential. Can magnetism borrow it, and how does a metal box keep a field out?

**You need:** 5.7, 5.5. **You get:** $\vec H=-\nabla\phi_m$ where no current flows, and the shielding factor of a shell.

## The idea

Where $\vec J=0$, $\nabla\times\vec H=0$, so $\vec H=-\nabla\phi_m$. A loop of current has

$$\phi_m=\frac{I\,\Omega}{4\pi} \tag{1}$$

with $\Omega$ the solid angle under which a surface bounded by the loop is seen. The price of a single value is a jump of $I$ across that surface. In linear matter $\phi_m$ obeys Laplace's equation, so a shell of permeability $\mu_r$ and radii $a<b$ in a uniform field is solved like a dielectric one:

$$\frac{B_{inside}}{B_0}=\frac{9\mu_r}{(2\mu_r+1)(\mu_r+2)-2(a/b)^3(\mu_r-1)^2} \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`MagneticScalar.LoopPotential(surface, I, p)` is (1), `DipolePotential` and `MagnetisedSphere` the other sources, `Shielding(a, b, μr)` is (2).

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

## The field from the potential

A loop of radius 1 m with 3 A: $-\nabla\phi_m$ against Biot and Savart.

```python
disc = em.Surfaces.Disc(V(0, 0), 1.0)
at = V(0.3, 0.2, 0.9)
from_potential = -em.VectorCalculus.Gradient(lambda x, y, z: em.MagneticScalar.LoopPotential(disc, 3.0, V(x, y, z)), at, 1e-4)
from_wire = em.Magnetostatics.BiotSavart(em.Curves.Circle(V(0, 0), 1.0), 3.0, 400)(at) / MU0
print(f'-grad phi   H = ({from_potential[0]:.4f}, {from_potential[1]:.4f}, {from_potential[2]:.4f}) A/m')
print(f'Biot-Savart H = ({from_wire[0]:.4f}, {from_wire[1]:.4f}, {from_wire[2]:.4f}) A/m')
check(norm(from_potential - from_wire) < 2e-3 * norm(from_wire), 'same field')
```

```text
-grad phi   H = (0.1363, 0.0909, 0.5727) A/m
Biot-Savart H = (0.1363, 0.0909, 0.5727) A/m
```

## The picture

How much of the outside field gets into a shell, against its permeability. The radii are examples.

```python
decades = np.linspace(0, 5, 200)
plt.figure(figsize=(8, 4))
for ratio, color in ((0.99, BLUE), (0.9, ORANGE), (0.5, GREEN)):
    plt.plot(decades, np.log10(em.MagneticScalar.Shielding(ratio, 1.0, 10 ** decades)), color=color, linewidth=2, label=f'a/b = {ratio}')
plt.xlabel('log10 of the relative permeability')
plt.ylabel('log10 of B inside / B outside')
plt.legend(loc='lower left')
plt.show()
```

![Figure 1](lesson.py_images/cell-008-1.png)

## Compute

A 2 mm wall on a shell of 20 cm outer radius, with $\mu_r=20000$, in the field of the Earth.

```python
factor = em.MagneticScalar.Shielding(0.198, 0.2, 20000)
print(f'inside {factor * 50e-6 * 1e9:.1f} nT of 50 uT: reduced {1 / factor:.0f} times')
print(f'a solid permeable ball instead pulls the field in: {em.MagneticScalar.FieldInPermeableSphere(50e-6, 20000) * 1e6:.1f} uT inside')
check(factor < 0.01 and abs(em.MagneticScalar.Shielding(0.198, 0.2, 1) - 1) < 1e-12, 'shielding')
```

```text
inside 376.0 nT of 50 uT: reduced 133 times
a solid permeable ball instead pulls the field in: 150.0 uT inside
```

### Answer

Yes, away from currents. A thin shell of high permeability carries the field lines round the hole: the more permeable and thicker, the better.

## Limits

$\mu_r$ is taken constant; real alloys saturate and lose permeability at high frequency, where eddy currents in a good conductor do the shielding instead.

## Exercises

1. Why is $\phi_m$ not single valued without the surface?
2. For large $\mu_r$, how does the factor depend on $\mu_r$?

### Solutions

1. A path round the wire has $\oint\vec H\cdot d\vec l=I$, not zero.
2. As $1/\mu_r$.

## Summary

- $\vec H=-\nabla\phi_m$ where $\vec J=0$.
- A loop's potential is its solid angle.
- Shielding goes as $1/\mu_r$.
