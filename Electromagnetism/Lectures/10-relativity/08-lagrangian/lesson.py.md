# 10.8 The Lagrangian of a charge and of the field

**Question.** Can all of the motion of a charge be said with one function?

**You need:** 7.9, 10.7. **You get:** the action, the canonical momentum and the field Lagrangian.

## The idea

A charge follows the path that makes the **action** $\int L\,dt$ stationary, with

$$L=-mc^2\sqrt{1-\frac{v^2}{c^2}}-q\,\phi+q\,\vec v\cdot\vec A \tag{1}$$

The Euler–Lagrange equations of (1) are the Lorentz force. The momentum conjugate to the position is $\vec P=\gamma m\vec v+q\vec A$, and the Hamiltonian $H=\sqrt{(\vec P-q\vec A)^2c^2+m^2c^4}+q\phi$. The field has the density $\mathcal L=\tfrac{\varepsilon_0}{2}E^2-\tfrac{1}{2\mu_0}B^2-\rho\phi+\vec J\cdot\vec A$, whose equations are the two of Maxwell with sources.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`LagrangianMechanics` has `Lagrangian`, `Action`, `EulerLagrange`, `CanonicalMomentum`, `Hamiltonian` and `FieldDensity`. It adds $mc^2$ to (1) and $-mc^2$ to $H$: constants that change no motion and keep the digits of slow particles.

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

## The action is least on the true path

Units with $q=m=1$, a uniform field $E=1$ along $x$. The true motion is $x=t^2/2$; bend it by $\epsilon\sin\pi t$.

```python
def action(bend):
    return em.LagrangianMechanics.Action(1.0, 1.0, lambda t: V(t * t / 2 + bend * np.sin(np.pi * t), 0),
                                         lambda x, y, z, t: -x, lambda x, y, z, t: V(0, 0), 0.0, 1.0)

bends = np.linspace(-0.3, 0.3, 41)
plt.figure(figsize=(8, 4))
plt.plot(bends, [action(b) for b in bends], color=BLUE, linewidth=2)
plt.xlabel('bend of the path')
plt.ylabel('action')
plt.show()
print(f'action {action(0):.6f}; bent by +0.1 {action(0.1):.6f}; by -0.1 {action(-0.1):.6f}')
check(action(0) < action(0.01) and action(0) < action(-0.01), 'stationary on the true motion')
```

![Figure 1](lesson.py_images/cell-006-1.png)

```text
action 0.333333; bent by +0.1 0.358007; by -0.1 0.358007
```

## Euler and Lagrange in a magnetic field

$B=2$ along $z$, from $\vec A=\tfrac12\vec B\times\vec r$: the true motion is a circle at angular speed 2.

```python
field = V(0, 0, 2)

def A(x, y, z, t):
    return np.cross(field, V(x, y, z)) * 0.5

def phi(x, y, z, t):
    return 0.0

right = em.LagrangianMechanics.EulerLagrange(1.0, 1.0, lambda t: V(np.sin(2 * t), np.cos(2 * t)), phi, A, 0.3, 1e-4, 1e-4)
wrong = em.LagrangianMechanics.EulerLagrange(1.0, 1.0, lambda t: V(np.sin(t), np.cos(t)), phi, A, 0.3, 1e-4, 1e-4)
print(f'left over on the circle at speed 2: {norm(right):.5f}')
print(f'left over on the circle at speed 1: {norm(wrong):.5f}')
check(norm(right) < 1e-4 and norm(wrong) > 0.5, 'Euler-Lagrange')
```

```text
left over on the circle at speed 2: 0.00000
left over on the circle at speed 1: 1.00000
```

## Momentum and energy of a fast electron

```python
velocity = V(0.6 * C0, 0.1 * C0)
a = V(1e-3, 2e-3)
P = em.LagrangianMechanics.CanonicalMomentum(ME, -QE, velocity, a)
legendre = np.dot(P, velocity) - em.LagrangianMechanics.Lagrangian(ME, -QE, velocity, 100.0, a)
H = em.LagrangianMechanics.Hamiltonian(ME, -QE, P, 100.0, a)
print(f'P.v - L = {legendre:.6E} J')
print(f'H       = {H:.6E} J')
print(f'field density of a plane wave: {em.LagrangianMechanics.FieldDensity(V(0, 300), V(0, 0, 300 / C0), 0.0, V(0, 0), 0.0, V(0, 0)):.1E} J/m^3')
check(abs(legendre / H - 1) < 1e-9, 'Legendre transform')
```

```text
P.v - L = 2.126076E-14 J
H       = 2.126076E-14 J
field density of a plane wave: -1.7E-20 J/m^3
```

### Answer

Yes: the Lagrangian (1). The same form, integrated over space with the field density, gives both the motion of charges and Maxwell's equations.

## Limits

The potentials enter, not the fields: a gauge change adds a total derivative to $L$ and changes nothing. Radiation reaction is not contained in (1).

## Exercises

1. What happens to $\vec P$ under $\vec A\to\vec A+\nabla\chi$?
2. Which quantity is conserved if $\phi$ and $\vec A$ do not depend on $x$?

### Solutions

1. It becomes $\vec P+q\nabla\chi$; $\vec P-q\vec A$ is unchanged.
2. $P_x$.

## Summary

- $L=-mc^2/\gamma-q\phi+q\vec v\cdot\vec A$.
- $\vec P=\gamma m\vec v+q\vec A$.
- The field has a Lagrangian density too.
