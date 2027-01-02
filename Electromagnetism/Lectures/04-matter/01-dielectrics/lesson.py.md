# 4.1 Dielectrics: polarisation and bound charge

**Question.** Why does an insulator between the plates of a capacitor let them hold more charge?

**You need:** 2.8, 2.6. **You get:** the fields P and D, and where the bound charge sits.

## The idea

An insulator has no free charges, but its molecules can stretch or turn into small dipoles. The dipole moment per unit volume is the **polarisation** $\vec P$. It acts like a charge density $\rho_b=-\nabla\cdot\vec P$ inside and $\sigma_b=\vec P\cdot\hat n$ on the surface. Gauss's law, written with the free charge only:

$$\vec D=\varepsilon_0\vec E+\vec P, \qquad \nabla\cdot\vec D=\rho_f \tag{1}$$

In a linear material $\vec P=\varepsilon_0(\varepsilon_r-1)\vec E$. From the molecules: **Clausius–Mossotti**, $\dfrac{\varepsilon_r-1}{\varepsilon_r+2}=\dfrac{n\alpha}{3\varepsilon_0}$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.Polarisation`, `Displacement`, `BoundCharge` and `ClausiusMossotti`.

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

A capacitor with free charge $\pm\sigma_f$ on the plates, filled with a material of $\varepsilon_r=4$.

```python
sigma, er = 1e-6, 4
E = V(sigma / (er * EPS0), 0)
P = em.Dielectrics.Polarisation(E, er)
D = em.Dielectrics.Displacement(E, er)
bound = em.Dielectrics.BoundCharge(P, (-1, 0, 0))
print(f'E = {E[0]:.0f} V/m (empty: {sigma / EPS0:.0f} V/m)')
print(f'D = {D[0] * 1e6:.3f} uC/m2, P = {P[0] * 1e6:.3f} uC/m2, bound charge on the face by the + plate {bound * 1e6:.3f} uC/m2')
```

```text
E = 28235 V/m (empty: 112941 V/m)
D = 1.000 uC/m2, P = 0.750 uC/m2, bound charge on the face by the + plate -0.750 uC/m2
```

## Check

The field is that of the free **and** bound charge together: $\varepsilon_0E=\sigma_f+\sigma_b$, and $D=\sigma_f$.

```python
print(f'eps0 E = {EPS0 * E[0] * 1e6:.3f} uC/m2, sigma_f + sigma_b = {(sigma + bound) * 1e6:.3f} uC/m2')
check(abs(EPS0 * E[0] - sigma - bound) < 1e-15 and abs(D[0] - sigma) < 1e-15, 'bound charge')
```

```text
eps0 E = 0.250 uC/m2, sigma_f + sigma_b = 0.250 uC/m2
```

## From molecules to $\varepsilon_r$

An invented gas with polarisability $\alpha=2\times10^{-40}$ C m²/V, at growing density. At low density $\varepsilon_r-1=n\alpha/\varepsilon_0$.

```python
alpha = 2e-40
for n in (2.5e25, 2.5e27, 2.5e28):
    print(f'n = {n:.1E}: Clausius-Mossotti {em.Dielectrics.ClausiusMossotti(n, alpha):.5f}, dilute {1 + n * alpha / EPS0:.5f}')
```

```text
n = 2.5E+25: Clausius-Mossotti 1.00056, dilute 1.00056
n = 2.5E+27: Clausius-Mossotti 1.05755, dilute 1.05647
n = 2.5E+28: Clausius-Mossotti 1.69565, dilute 1.56470
```

### Answer

The material's dipoles leave a bound charge on its faces that cancels part of the field of the plates. For the same charge the voltage is $\varepsilon_r$ times smaller: $C$ grows by $\varepsilon_r$.

## Limits

Linear, isotropic materials at low frequency. In crystals $\varepsilon$ is a tensor; ferroelectrics remember; strong fields break the insulator down.

## Exercises

1. How much energy density is there in the dielectric?
2. What is $\rho_b$ for a uniform $\vec P$?

### Solutions

1. $\tfrac12\vec D\cdot\vec E=\varepsilon_r\varepsilon_0E^2/2$.
2. Zero inside: only surface charge.

## Summary

- $\vec D=\varepsilon_0\vec E+\vec P$ has the free charge as its source.
- Bound charge: $-\nabla\cdot\vec P$ inside, $\vec P\cdot\hat n$ on faces.
