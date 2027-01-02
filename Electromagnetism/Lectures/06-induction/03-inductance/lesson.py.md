# 6.3 Lenz's rule and inductance

**Question.** A coil resists changes of its current. Where does that come from?

**You need:** 5.3, 6.1. **You get:** the inductance of a solenoid and the RL transient.

## The idea

The current of a coil makes a flux through the coil itself, proportional to the current: $N\Phi = LI$. By Faraday a changing current induces

$$\mathcal E = -L\,\frac{dI}{dt} \tag{1}$$

against the change (Lenz). $L$ is the **inductance**. For a long solenoid ($N$ turns, length $l$, section $A$), $B=\mu_0NI/l$ gives $L=\mu_0N^2A/l$. A source $V$ with a resistor and a coil obeys $V = RI + L\,dI/dt$, so

$$I(t) = \frac VR\left(1-e^{-t/\tau}\right),\qquad\tau = \frac LR \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Induction.SolenoidInductance(turns, area, length)` is $L$; `Induction.RlCurrent` is (2).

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

1000 turns, 20 cm long, 2 cm radius, in series with 10 Ω, connected to 5 V.

```python
length, area, R, volts = 0.2, np.pi * 0.02 ** 2, 10, 5
L = em.Induction.SolenoidInductance(1000, area, length)
tau = L / R
t = np.linspace(0, 5 * tau, 101)
plt.figure(figsize=(8, 4))
plt.plot(t * 1e3, em.Induction.RlCurrent(volts, R, L, t), color=BLUE, linewidth=2, label='current (A)')
plt.plot(t * 1e3, volts * np.exp(-t / tau) / 10, color=ORANGE, linewidth=2, label='coil voltage (V) / 10')
plt.xlabel('time (ms)')
plt.legend(loc='center right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The inductance and the time constant.

```python
print(f'L = {L * 1e3:.3f} mH, tau = {tau * 1e3:.3f} ms')
print(f'current after one tau: {em.Induction.RlCurrent(volts, R, L, tau):.4f} A of {volts / R:g} A')
```

```text
L = 7.896 mH, tau = 0.790 ms
current after one tau: 0.3161 A of 0.5 A
```

## Check

Solve $L\,dI/dt = V - RI$ step by step (the midpoint method) and compare with (2) at $t=\tau$.

```python
n = 1000
h, current = tau / n, 0.0
for i in range(n):
    half = current + h / 2 * (volts - R * current) / L
    current += h * (volts - R * half) / L
print(f'stepped {current:.6f} A, formula {em.Induction.RlCurrent(volts, R, L, tau):.6f} A')
check(abs(current - em.Induction.RlCurrent(volts, R, L, tau)) < 1e-6, 'RL transient')
```

```text
stepped 0.316060 A, formula 0.316060 A
```

### Answer

The coil's own changing flux induces a voltage against the change, $-L\,dI/dt$. At the first instant it equals the source and no current flows; then the current grows with time constant $L/R$. Interrupting the current quickly makes $dI/dt$ huge, and so the voltage.

## Limits

The long solenoid formula overestimates a short coil. An iron core multiplies $L$ but saturates.

## Exercises

1. How does $L$ change if the turns are doubled in the same length?
2. Why do relay coils carry a diode in parallel?

### Solutions

1. Four times.
2. It gives the current a path when the switch opens, avoiding a voltage spike.

## Summary

- $L = N\Phi/I$, $\mathcal E=-L\,dI/dt$.
- RL time constant $L/R$.
