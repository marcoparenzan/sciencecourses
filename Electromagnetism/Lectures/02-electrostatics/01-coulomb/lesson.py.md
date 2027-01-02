# 2.1 Coulomb's law

**Question.** Two charges push or pull each other. By how much, and how does it compare with gravity?

**You need:** 1.1. **You get:** the inverse square law and the size of the electric force.

## The idea

Two point charges at rest, a distance $r$ apart:

$$\vec F = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1q_2}{r^2}\,\hat r \tag{1}$$

Like charges repel, unlike charges attract. $\varepsilon_0 = 8.854\times10^{-12}$ F/m, so $K = 1/4\pi\varepsilon_0 \approx 8.99\times10^9$ N m²/C². The force on charge 2 is $q_2\vec E$, where $\vec E = Kq_1\hat r/r^2$ is the field of charge 1.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Electrostatics.Force(on, by)` is (1) for two `PointCharge<T>`; `EmConstants<T>` holds the constants in any number type.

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

Two charges of $1\,\mu$C: the force against the distance.

```python
r = np.linspace(0.05, 0.5, 91)
def push(d):
    return em.Electrostatics.Force((1e-6, d, 0, 0), (1e-6, 0, 0, 0))[0]

plt.figure(figsize=(7, 4))
plt.plot(r, [push(d) for d in r], color=BLUE, linewidth=2)
plt.xlabel('distance (m)')
plt.ylabel('force (N)')
plt.title('1 uC and 1 uC')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

Doubling the distance divides the force by four.

```python
for d in (0.1, 0.2, 0.4):
    print(f'r = {d:g} m: F = {push(d):.4f} N')
```

```text
r = 0.1 m: F = 0.8988 N
r = 0.2 m: F = 0.2247 N
r = 0.4 m: F = 0.0562 N
```

## Check

Electron and proton: the electric force over the gravitational one, $\dfrac{Ke^2}{G m_e m_p}$. The distance cancels. The denominator is about $10^{-67}$: not every number type can hold it.

```python
print(f'float32 gravity term {np.float32(GRAV * ME * MP):.2E}')
print(f'float64 gravity term {GRAV * ME * MP:.2E}')
ratio = K * QE * QE / (GRAV * ME * MP)
print(f'ratio {ratio:.4E}')
check(2.2e39 < ratio < 2.3e39, 'about 2.27e39')
```

```text
float32 gravity term 0.00E+00
float64 gravity term 1.02E-67
ratio 2.2687E+39
```

### Answer

The force follows (1): it falls with the square of the distance. Between an electron and a proton it is about $2.3\times10^{39}$ times the gravitational force. We do not notice it because matter is almost exactly neutral. In `float` the gravitational term becomes zero: the choice of number type matters.

## Limits

(1) holds for charges **at rest**, small compared with their distance. Moving charges also make magnetic fields, and changes travel at the speed of light (part 10).

## Exercises

1. Force between $+2$ nC and $-2$ nC at 1 cm?
2. What distance halves the force of two charges 10 cm apart?

### Solutions

1. $K\cdot 4\times10^{-18}/10^{-4} \approx 3.6\times10^{-4}$ N, attractive.
2. $10\sqrt2 \approx 14.1$ cm.

## Summary

- $F = Kq_1q_2/r^2$, along the line joining the charges.
- The electric force dwarfs gravity; neutrality hides it.
