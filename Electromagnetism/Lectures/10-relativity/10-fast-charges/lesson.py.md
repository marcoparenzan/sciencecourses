# 10.10 A charge at nearly the speed of light

**Question.** Keep pushing an electron: what happens to its speed?

**You need:** 10.3, 7.4. **You get:** the relativistic motion in electric and magnetic fields.

## The idea

The Lorentz force holds with the relativistic momentum:

$$\frac{d}{dt}(\gamma m\vec v)=q(\vec E+\vec v\times\vec B) \tag{1}$$

A constant force gives $v=at/\sqrt{1+(at/c)^2}$. In a magnetic field the radius is $r=\gamma mv/qB$ and the frequency $qB/\gamma m$ falls as the energy grows.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Push(r, u, E, B, q/m, dt)` steps $u=\gamma v$; `ConstantForceSpeed` is the exact law.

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

An electron in a field of 1 MV/m, followed for 10 ns.

```python
a = QE * 1e6 / ME
t = np.linspace(0, 10e-9, 201)
plt.figure(figsize=(8, 4))
plt.plot(t * 1e9, a * t / C0, color=GRAY, linewidth=2, linestyle='--', label='Newton')
plt.plot(t * 1e9, em.Relativity.ConstantForceSpeed(a, t) / C0, color=BLUE, linewidth=2, label='relativity')
plt.xlabel('t (ns)')
plt.ylabel('v / c')
plt.ylim(0, 2)
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

The numerical push against the exact law, and a turn in a magnetic field where the speed must not change.

```python
r, u = V(0, 0), V(0, 0)
dt = 1e-11
for i in range(1000):
    r, u = em.Relativity.Push(r, u, (1e6, 0, 0), (0, 0, 0), a / 1e6, dt)
speed = u[0] / np.sqrt(1 + np.dot(u, u) / C0 ** 2)
print(f'stepped {speed / C0:.6f} c, exact {em.Relativity.ConstantForceSpeed(a, 10e-9) / C0:.6f} c')
w, x = V(3 * C0, 0), V(0, 0)
for i in range(1000):
    x, w = em.Relativity.Push(x, w, (0, 0, 0), (0, 0, 0.1), QE / ME, 1e-12)
print(f'in B: |gamma v| / c = {norm(w) / C0:.6f}')
check(abs(speed / em.Relativity.ConstantForceSpeed(a, 10e-9) - 1) < 1e-6 and abs(norm(w) / C0 - 3) < 1e-12, 'relativistic push')
```

```text
stepped 0.985782 c, exact 0.985782 c
in B: |gamma v| / c = 3.000000
```

### Answer

It creeps towards $c$ and never gets there; the energy and the momentum keep growing.

## Limits

Given external fields; the radiation of the accelerated charge and its reaction are left out (9.5).

## Exercises

1. Why does a cyclotron fail at high energy?
2. The radius of a 1 GeV electron in 1 T?

### Solutions

1. The frequency drops as $\gamma$ grows.
2. About $p/eB\approx3.3$ m.

## Summary

- $d(\gamma m\vec v)/dt=q(\vec E+\vec v\times\vec B)$.
- Speed saturates at $c$, momentum does not.
