# 10.2 Proper time: moving clocks

**Question.** A particle that lives two microseconds is made 15 km up. How does it reach the ground?

**You need:** 10.1. **You get:** proper time along any motion.

## The idea

A clock carried along a path measures its **proper time**

$$\tau=\int\sqrt{1-\frac{v(t)^2}{c^2}}\;dt \tag{1}$$

which is never longer than the time $t$ of the frame in which $v$ is measured. The invariant interval $c^2d\tau^2=c^2dt^2-dx^2$ is the same for every observer.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.ProperTime(speed, from, to)` is (1) for any speed; `Gamma` and `ConstantForceSpeed` give the factor and the motion at constant acceleration.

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

A muon with a mean life of 2.197 µs; its speed and height here are examples.

```python
beta, height, life = 0.999, 15e3, 2.197e-6
t = height / (beta * C0)
tau = em.Relativity.ProperTime(lambda s: beta * C0, 0.0, t)
print(f"time in the ground frame {t * 1e6:.1f} us, on the muon's clock {tau * 1e6:.2f} us (gamma = {em.Relativity.Gamma(beta):.1f})")
print(f'surviving: {np.exp(-tau / life):.1%} (without dilation {np.exp(-t / life):.1E})')
check(abs(tau * em.Relativity.Gamma(beta) / t - 1) < 1e-12, 'constant speed')
```

```text
time in the ground frame 50.1 us, on the muon's clock 2.24 us (gamma = 22.4)
surviving: 36.1% (without dilation 1.3E-10)
```

## The travelling twin

A trip with a steady 1 g felt on board: speed up, slow down, and the same back. Each quarter lasts a chosen time on the clock at home.

```python
g, year = 9.81, 365.25 * 86400
years = np.linspace(0.1, 10, 60)
ship = np.array([4 * em.Relativity.ProperTime(lambda s: em.Relativity.ConstantForceSpeed(g, s), 0.0, y * year) / year for y in years])
plt.figure(figsize=(8, 4))
plt.plot(4 * years, 4 * years, color=GRAY, linewidth=1, label='at home')
plt.plot(4 * years, ship, color=BLUE, linewidth=2, label='on board')
plt.xlabel('duration of the trip at home (years)')
plt.ylabel('years elapsed')
plt.legend(loc='upper left')
plt.show()
print(f'40 years at home are {ship[-1]:.1f} years on board')
check(np.all(ship < 4 * years), 'the traveller is younger')
```

![Figure 1](lesson.py_images/cell-008-1.png)

```text
40 years at home are 11.7 years on board
```

### Answer

Its clock runs slow by $\gamma$: only a few lifetimes pass on board while the ground counts many. Seen from the muon, the 15 km are contracted.

## Limits

Equation (1) holds for accelerated clocks too. Gravity also changes the rate of clocks: that needs general relativity.

## Exercises

1. At which speed does a clock run at half rate?
2. Which twin is younger, and why is the situation not symmetric?

### Solutions

1. $v=\sqrt3/2\,c$.
2. The traveller: they accelerate and change inertial frame, the one at home does not.

## Summary

- $d\tau=dt\sqrt{1-v^2/c^2}$.
- The straight path in spacetime has the longest proper time.
