# 8.9 From fields to circuits

**Question.** Circuit theory never mentions E and B. When is that allowed?

**You need:** 7.1, 6.2, 7.6, 7.7. **You get:** the condition for lumped circuits, and the impedance of a cable.

## The idea

Kirchhoff's laws are Maxwell's equations with two assumptions:

- **KCL** is continuity (7.1) with no charge piling up at the nodes;
- **KVL** is $\oint\vec E\cdot d\vec l = 0$, true if no changing flux crosses the loops of the circuit;

and the changing fields are kept **inside** the components: $\vec E$ in capacitors, $\vec B$ in inductors. All this needs the circuit to be much smaller than the wavelength, $\lambda = c/f$. A useful rule: size below $\lambda/10$.

Beyond it, a cable has capacitance and inductance per metre, and behaves as a **transmission line** with

$$Z_0 = \sqrt{L'/C'},\qquad v = 1/\sqrt{L'C'} \tag{1}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Wavelength`, `Capacitance.Coaxial`, `Induction.CoaxialInductance`, `Waveguides.Impedance` and `Waves.Speed`.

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

The largest size that can be treated as lumped, against the frequency.

```python
decades = np.linspace(1, 10, 91)
plt.figure(figsize=(8, 4))
plt.plot(decades, np.log10(em.Waves.Wavelength(10 ** decades) / 10), color=BLUE, linewidth=2)
plt.xlabel('log10 of the frequency (Hz)')
plt.ylabel('log10 of lambda / 10 (m)')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The phase difference between the ends of 10 cm of wire.

```python
for f in (50, 1e6, 100e6, 2.4e9):
    wavelength = em.Waves.Wavelength(f)
    print(f'f = {f:10.1E} Hz: lambda = {wavelength:12.3f} m, phase along 10 cm = {360 * 0.1 / wavelength:8.3f} degrees')
```

```text
f =    5.0E+01 Hz: lambda =  5995849.160 m, phase along 10 cm =    0.000 degrees
f =    1.0E+06 Hz: lambda =      299.792 m, phase along 10 cm =    0.120 degrees
f =    1.0E+08 Hz: lambda =        2.998 m, phase along 10 cm =   12.008 degrees
f =    2.4E+09 Hz: lambda =        0.125 m, phase along 10 cm =  288.199 degrees
```

## Check

The coaxial cable of 7.6 in air, outer over inner radius $b/a = 3$.

```python
cap, ind = em.Capacitance.Coaxial(1.0, 3.0), em.Induction.CoaxialInductance(1.0, 3.0)
z0 = em.Waveguides.Impedance(ind, cap)
print(f"C' = {cap * 1e12:.2f} pF/m, L' = {ind * 1e9:.2f} nH/m")
print(f'Z0 = {z0:.2f} ohm, v = {em.Waves.Speed(ind, cap) / C0:.6f} c')
check(abs(z0 - 59.96 * np.log(3)) < 0.05, 'Z0')
```

```text
C' = 50.64 pF/m, L' = 219.72 nH/m
Z0 = 65.87 ohm, v = 1.000000 c
```

### Answer

When the circuit is small compared with the wavelength: then every part sees the same instant, and voltages and currents are enough. At mains frequency the wavelength is 6000 km, so a building is small; at 2.4 GHz a few centimetres already need the fields, or at least the transmission line. The signal in a cable travels at the speed of light of its insulator: it is the field that moves.

## Limits

The $\lambda/10$ rule is a convention; what is acceptable depends on the accuracy wanted. Real circuits also radiate and couple through stray capacitance and inductance.

## Exercises

1. Is a 30 cm board lumped at 1 MHz? At 1 GHz?
2. What changes in the coax if it is filled with $\varepsilon_r = 2.25$?

### Solutions

1. Yes ($\lambda = 300$ m); no ($\lambda = 30$ cm).
2. $C'$ grows by 2.25, $Z_0$ and $v$ fall by 1.5.

## Summary

- Circuit laws are the slow limit of Maxwell's equations.
- Size below $\lambda/10$, otherwise think of waves.
