# 4.6 The vacuum diode: current limited by its own charge

**Question.** Electrons boil off a hot plate towards a positive one. Why is the current not proportional to the voltage?

**You need:** 2.5, 7.4. **You get:** the Child-Langmuir law.

## The idea

The electrons in flight are a charge cloud that weakens the field at the cathode. The current grows until that field is zero. Three equations hold together: Poisson $V''=-\rho/\varepsilon_0$, energy $\tfrac12mv^2=eV$, and a steady current $J=\rho v$. Their solution is $V=V_a(x/d)^{4/3}$ and

$$J=\frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{m}}\,\frac{V_a^{3/2}}{d^2} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Conduction.ChildLangmuir(V, d)` is (1).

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

The potential in a diode with and without the space charge.

```python
x = np.linspace(0, 1, 101)
plt.figure(figsize=(8, 4))
plt.plot(x, x, color=GRAY, linewidth=2, linestyle='--', label='empty gap')
plt.plot(x, x ** (4 / 3), color=BLUE, linewidth=2, label='with space charge')
plt.xlabel('x / d')
plt.ylabel('V / Va')
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

A gap of 5 mm.

```python
for volts in (10, 40, 160):
    print(f'{volts:4} V: J = {em.Conduction.ChildLangmuir(volts, 5e-3):.2f} A/m2')
```

```text
  10 V: J = 2.95 A/m2
  40 V: J = 23.62 A/m2
 160 V: J = 188.94 A/m2
```

## Check

Put the solution back: $\rho=J/v$ must equal $-\varepsilon_0V''$ (with the sign of the electron).

```python
Va, d, h = 100, 5e-3, 1e-6
J = em.Conduction.ChildLangmuir(Va, d)

def potential(s):
    return Va * (s / d) ** (4 / 3)

for s in (0.2 * d, 0.5 * d, 0.9 * d):
    second = (potential(s + h) - 2 * potential(s) + potential(s - h)) / (h * h)
    density = J / np.sqrt(2 * QE * potential(s) / ME)
    print(f'x/d = {s / d:.1f}: eps0 V\'\' = {EPS0 * second:.4E}, J / v = {density:.4E}')
    check(abs(EPS0 * second / density - 1) < 1e-4, 'Poisson')
```

```text
x/d = 0.2: eps0 V'' = 4.6026E-05, J / v = 4.6026E-05
x/d = 0.5: eps0 V'' = 2.4987E-05, J / v = 2.4987E-05
x/d = 0.9: eps0 V'' = 1.6886E-05, J / v = 1.6886E-05
```

### Answer

The electrons already on their way push back those at the cathode: $J\propto V^{3/2}/d^2$, not Ohm's law.

## Limits

Plane electrodes, electrons leaving at rest, a cathode that can always give more. At low temperature the emission itself limits the current.

## Exercises

1. By how much does $J$ grow if $V_a$ is multiplied by 4?
2. Where are the electrons densest?

### Solutions

1. By 8.
2. At the cathode, where they are slowest.

## Summary

- Space charge makes the potential $x^{4/3}$.
- $J\propto V^{3/2}/d^2$.
