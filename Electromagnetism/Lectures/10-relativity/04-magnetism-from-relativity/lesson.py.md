# 10.4 Magnetism is electricity seen in motion

**Question.** A charge moves beside a wire and is pushed by the magnetic field. In the frame of the charge it is at rest: what pushes it?

**You need:** 10.1, 5.3. **You get:** the magnetic force as an effect of length contraction.

## The idea

A neutral wire: fixed positive charges $\lambda$ and electrons $-\lambda$ drifting at $u$. In the frame of a charge moving at $v$ along the wire the two lines contract differently, and the wire becomes **charged**:

$$\lambda'=\gamma_v\,\lambda\,\frac{uv}{c^2} \tag{1}$$

(for electrons drifting opposite to $v$). The electric force of $\lambda'$ is the magnetic force $qv\mu_0I/2\pi r$ of the first frame, times $\gamma_v$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.BoostFields(E, B, β)` transforms the fields; `Magnetostatics.WireField` and `Electrostatics.LineField` give them.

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

The field of a wire with 10 A, seen at 1 cm by a charge moving at different speeds.

```python
# The wire lies along x, the direction of motion: beside it, B points along z.
B = V(0, 0, norm(em.Magnetostatics.WireField(10.0, (0.01, 0, 0))))
print(f'in the wire\'s frame: B = {norm(B) * 1e3:.3f} mT, E = 0')
for beta in (1e-6, 0.5):
    e, b = em.Relativity.BoostFields((0, 0, 0), B, beta)
    magnetic = norm(np.cross(V(beta * C0, 0), B))
    print(f"beta = {beta}: E' = {norm(e):.3E} V/m, gamma v B = {em.Relativity.Gamma(beta) * magnetic:.3E} V/m")
    check(abs(norm(e) / (em.Relativity.Gamma(beta) * magnetic) - 1) < 1e-12, 'force in the two frames')
```

```text
in the wire's frame: B = 0.200 mT, E = 0
beta = 1e-06: E' = 5.996E-02 V/m, gamma v B = 5.996E-02 V/m
beta = 0.5: E' = 3.462E+04 V/m, gamma v B = 3.462E+04 V/m
```

## The charge on the wire

A drift speed of 0.1 mm/s is enough.

```python
u, v = 1e-4, 1e5
lam, gamma = 10 / u, em.Relativity.Gamma(v / C0)
charged = gamma * lam * u * v / C0 ** 2
field = em.Electrostatics.LineField(charged, 0.01)
expected = gamma * v * MU0 * 10 / (2 * np.pi * 0.01)
print(f"lambda' = {charged:.3E} C/m, its field {field:.3f} V/m, gamma v B = {expected:.3f} V/m")
check(abs(field / expected - 1) < 1e-9, 'length contraction')
```

```text
lambda' = 1.113E-11 C/m, its field 20.000 V/m, gamma v B = 20.000 V/m
```

### Answer

An electric field. In the moving frame the wire carries a net charge, because positive and negative lines contract by different amounts.

## Limits

This derives the force for one situation; magnetism as a whole needs the transformation of all the fields (10.6). Electric and magnetic parts are frame dependent, their effects are not.

## Exercises

1. How can so slow a drift give a measurable force?
2. What if the charge moves with the electrons?

### Solutions

1. The charges in the wire are enormous and cancel exactly at rest.
2. The force is the same law: attraction between parallel currents.

## Summary

- A magnetic force in one frame is electric in another.
- A neutral current-carrying wire is charged for a moving observer.
