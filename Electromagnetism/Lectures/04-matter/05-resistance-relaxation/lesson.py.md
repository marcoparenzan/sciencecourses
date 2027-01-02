# 4.5 Resistance and charge relaxation

**Question.** How is resistance related to capacitance, and how fast does charge leave the inside of a conductor?

**You need:** 4.4, 2.8. **You get:** the identity RC = ε/σ.

## The idea

In a steady current $\nabla\cdot\vec J=0$ and $\vec J=\sigma\vec E$: the potential solves Laplace's equation, as in electrostatics. For the same electrodes in a uniform medium therefore

$$RC=\frac{\varepsilon}{\sigma} \tag{1}$$

Inside a conductor, continuity and Gauss give $\partial_t\rho=-\sigma\rho/\varepsilon$: a charge placed there disappears as $e^{-t/\tau}$ with the **relaxation time** $\tau=\varepsilon/\sigma$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.CoaxialResistance`, `Conduction.RelaxationTime(εr, σ)` and `Capacitance.Coaxial`.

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

The insulation of 100 m of coaxial cable, $a=1$ mm, $b=3$ mm, $\varepsilon_r=2.3$, $\sigma=10^{-14}$ S/m.

```python
R = em.Conduction.CoaxialResistance(1e-3, 3e-3, 100.0, 1e-14)
C = em.Capacitance.Coaxial(1e-3, 3e-3) * 2.3 * 100
print(f'R = {R:.2E} ohm, C = {C * 1e9:.2f} nF, RC = {R * C:.1f} s, eps / sigma = {em.Conduction.RelaxationTime(2.3, 1e-14):.1f} s')
check(abs(R * C / em.Conduction.RelaxationTime(2.3, 1e-14) - 1) < 1e-12, 'RC = eps / sigma')
```

```text
R = 1.75E+11 ohm, C = 11.65 nF, RC = 2036.5 s, eps / sigma = 2036.5 s
```

## The relaxation times

From a metal to a good insulator: thirty orders of magnitude.

```python
for name, er, sigma in (('copper', 1, 5.96e7), ('sea water', 80, 4.0), ('glass', 6, 1e-12), ('fused quartz', 3.8, 1e-17)):
    print(f'{name:<13} tau = {em.Conduction.RelaxationTime(er, sigma):.1E} s')
```

```text
copper        tau = 1.5E-19 s
sea water     tau = 1.8E-10 s
glass         tau = 5.3E+01 s
fused quartz  tau = 3.4E+06 s
```

### Answer

$RC=\varepsilon/\sigma$: measure one and the other is known. In copper the inside is neutral after about $10^{-19}$ s; in good insulators a charge stays for days.

## Limits

The time for copper is shorter than the collision time (4.4), so Ohm's law is not really valid on that scale: the number only says "at once".

## Exercises

1. The resistance of a hemisphere electrode of radius $a$ into ground?
2. Why does (1) not depend on the shape?

### Solutions

1. $1/2\pi\sigma a$.
2. Both come from the same solution of Laplace's equation.

## Summary

- Steady currents obey Laplace like static fields.
- $\tau=\varepsilon/\sigma$ is the time of charge relaxation.
