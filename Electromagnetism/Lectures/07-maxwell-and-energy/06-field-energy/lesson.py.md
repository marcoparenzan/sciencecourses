# 7.6 Energy stored in the fields

**Question.** A charged capacitor and a coil with current hold energy. Where is it?

**You need:** 2.4, 5.3, 6.3. **You get:** the energy densities of the two fields.

## The idea

The energy can be counted in the fields themselves, per unit volume:

$$u = \frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0} \tag{1}$$

Integrated over space it gives the familiar $CV^2/2$ of a capacitor and $LI^2/2$ of a coil.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`FieldEnergy.Density(E, B)` is (1); `Capacitance.Coaxial` and `Induction.CoaxialInductance` are $C\'$ and $L\'$.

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

A coaxial cable, inner radius 1 mm, outer 3 mm, carrying 1 A and held at 10 V: energy per metre in each shell of radius $r$. Both fall as $1/r$. The electric energy is much smaller here, so it is drawn twenty times larger.

```python
a, b, volts, current = 1e-3, 3e-3, 10, 1

def E_at(r):
    return (volts / (r * np.log(b / a)), 0, 0)

def B_at(r):
    return em.Magnetostatics.WireField(current, (r, 0, 0))

radius = np.linspace(a, b, 101)
plt.figure(figsize=(8, 4))
plt.plot(radius * 1000, [em.FieldEnergy.Density(E_at(r), (0, 0, 0)) * 2 * np.pi * r * 1e6 * 20 for r in radius], color=BLUE, linewidth=2, label='electric x 20')
plt.plot(radius * 1000, [em.FieldEnergy.Density((0, 0, 0), B_at(r)) * 2 * np.pi * r * 1e6 for r in radius], color=ORANGE, linewidth=2, label='magnetic')
plt.xlabel('radius (mm)')
plt.ylabel('uJ per metre of cable and of radius')
plt.ylim(0, 120)
plt.legend()
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Add the shells. Then compare with $C'V^2/2$ and $L'I^2/2$, where per metre $C' = 2\pi\varepsilon_0/\ln(b/a)$ and $L' = \mu_0\ln(b/a)/2\pi$.

```python
n = 2000
h = (b - a) / n
r = a + (np.arange(n) + 0.5) * h
electric = sum(em.FieldEnergy.Density(E_at(s), (0, 0, 0)) * 2 * np.pi * s for s in r) * h
magnetic = sum(em.FieldEnergy.Density((0, 0, 0), B_at(s)) * 2 * np.pi * s for s in r) * h
capacitance, inductance = em.Capacitance.Coaxial(a, b), em.Induction.CoaxialInductance(a, b)
print(f'electric: fields {electric * 1e9:.4f} nJ/m, C V^2 / 2 = {capacitance * volts ** 2 / 2 * 1e9:.4f} nJ/m')
print(f'magnetic: fields {magnetic * 1e9:.4f} nJ/m, L I^2 / 2 = {inductance * current ** 2 / 2 * 1e9:.4f} nJ/m')
```

```text
electric: fields 2.5319 nJ/m, C V^2 / 2 = 2.5319 nJ/m
magnetic: fields 109.8612 nJ/m, L I^2 / 2 = 109.8612 nJ/m
```

## Check

The two ways of counting agree.

```python
check(abs(electric / (capacitance * 50) - 1) < 1e-6 and abs(magnetic / (inductance / 2) - 1) < 1e-6, 'field energy')
print('both agree')
```

```text
both agree
```

### Answer

In the space where the fields are, with density (1). Counting it there gives the same totals as the circuit formulas, and it keeps making sense for waves, where there is no capacitor to hold it.

## Limits

Inside materials part of the energy goes into polarising them, and the formulas use $\vec D$ and $\vec H$. The energy of a point charge counted this way is infinite.

## Exercises

1. Energy density of a 1 T field?
2. And of $3\times10^6$ V/m, where air breaks down?

### Solutions

1. $1/2\mu_0 \approx 398$ kJ/m³.
2. $\approx 40$ J/m³: magnetic storage is far denser.

## Summary

- $u=\varepsilon_0E^2/2+B^2/2\mu_0$.
- Its integral is $CV^2/2$, $LI^2/2$.
