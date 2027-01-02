# 9.1 Retarded potentials and moving charges

**Question.** If news travels at the speed of light, what field does a moving charge make here and now?

**You need:** 7.9. **You get:** the retarded time and the Liénard–Wiechert fields.

## The idea

In the Lorenz gauge the potentials are those of the charges **as they were** when the signal left:

$$t_r=t-\frac{|\vec r-\vec w(t_r)|}{c} \tag{1}$$

For a point charge this gives two terms. One depends on the velocity and falls as $1/r^2$: the Coulomb field carried along. The other needs an **acceleration** and falls as $1/r$: radiation.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.RetardedTime(path, p, t)` solves (1); `LienardWiechert(q, position, velocity, acceleration, p, t)` returns $E$ and $B$; `Trajectories` has ready-made motions.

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

A charge oscillating along $z$ with amplitude 1 cm at 1 GHz.

```python
position, velocity, acceleration = em.Trajectories.Oscillator(0.01, 2 * np.pi * 1e9)
point = V(3, 0, 0)
t = 20e-9
tr = em.Radiation.RetardedTime(position, point, t)
print(f'retarded time {tr * 1e9:.4f} ns, delay {(t - tr) * 1e9:.4f} ns, distance / c {3 / C0 * 1e9:.4f} ns')
where = V(0, 0, 0.01 * np.sin(2 * np.pi * 1e9 * tr))          # the same motion, written out
check(abs((t - tr) * C0 - norm(point - where)) < 1e-6, 'light travel')
```

```text
retarded time 9.9931 ns, delay 10.0069 ns, distance / c 10.0069 ns
```

## Near and far

The largest field across the line of sight over one period, times the distance: constant once radiation dominates.

```python
for d in (0.02, 1, 10, 100):
    largest = max(abs(em.Radiation.LienardWiechert(QE, position, velocity, acceleration, (d, 0, 0), 1e-6 + i * 1e-11)[0][2]) for i in range(100))
    print(f'r = {d:5g} m: r * E_z = {d * largest:.3E} V')
```

```text
r =  0.02 m: r * E_z = 2.295E-08 V
r =     1 m: r * E_z = 6.317E-09 V
r =    10 m: r * E_z = 6.324E-09 V
r =   100 m: r * E_z = 6.323E-09 V
```

### Answer

The field set by where the charge was and how it moved at the retarded time. If it was accelerating, part of that field travels away for good.

## Limits

A point charge, whose own field acting back on it is a notorious difficulty and is left out here.

## Exercises

1. For a charge at rest, what are $t_r$ and the two terms?
2. What do we see when we look at a star 10 light years away?

### Solutions

1. $t-r/c$; Coulomb, and nothing else.
2. The star as it was 10 years ago.

## Summary

- Fields are made at the retarded time.
- Acceleration gives a $1/r$ field: radiation.
