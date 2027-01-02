# 10.7 Maxwell's equations in four dimensions

**Question.** Do the four equations keep their form in a moving frame?

**You need:** 10.6, 7.3. **You get:** two tensor equations, and a numerical test of invariance.

## The idea

With $J^\mu=(c\rho,\vec J)$ the four equations become two:

$$\partial_\mu F^{\mu\nu}=\mu_0J^\nu, \qquad \partial_{[\lambda}F_{\mu\nu]}=0 \tag{1}$$

Both sides are tensors, so the equations hold in every frame. Charge conservation is $\partial_\mu J^\mu=0$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Relativity.Boost` and `BoostFields` move points and fields; `Maxwell.Residuals` says whether the moved fields still solve the equations.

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

Take a plane wave, see it from a frame at $0.6c$, and test the four equations there. In that frame the point $(t',x')$ is the boost backwards of $(t,x)$, and the fields are the boosted ones.

```python
E, B = em.Fields.PlaneWave(1.0, 2.0)

def moving(p, t):
    lab = em.Relativity.Boost((C0 * t, p[0], p[1], p[2]), -0.6)
    q, tl = lab[1:], lab[0] / C0
    return em.Relativity.BoostFields(E(q, tl), B(q, tl), 0.6)

at, t, dx = V(0.3, 0.2), 1e-9, 1e-5
dt = dx / C0
def d(axis, which):
    step = np.zeros(3)
    step[axis] = dx
    return (moving(at + step, t)[which] - moving(at - step, t)[which]) / (2 * dx)

de, db = [d(i, 0) for i in range(3)], [d(i, 1) for i in range(3)]
div_e, div_b = de[0][0] + de[1][1] + de[2][2], db[0][0] + db[1][1] + db[2][2]
curl = lambda g: V(g[1][2] - g[2][1], g[2][0] - g[0][2], g[0][1] - g[1][0])
faraday = curl(de) + (moving(at, t + dt)[1] - moving(at, t - dt)[1]) / (2 * dt)
ampere = curl(db) - MU0 * EPS0 * (moving(at, t + dt)[0] - moving(at, t - dt)[0]) / (2 * dt)
print(f'div E {abs(div_e):.6f}, div B {abs(div_b):.6f}, Faraday {norm(faraday):.6f}, c Ampere {norm(ampere) * C0:.6f}')
check(norm(faraday) < 1e-6 and norm(ampere) * C0 < 1e-5, 'still a solution')
```

```text
div E 0.000000, div B 0.000000, Faraday 0.000000, c Ampere 0.000000
```

The moving observer sees a different frequency and amplitude (Doppler): both are multiplied by $\gamma(1-\beta)$.

```python
seen = moving(V(0, 0), 0)[0]
print(f'amplitude {seen[1]:.6f}, gamma (1 - beta) = {em.Relativity.Gamma(0.6) * 0.4:.6f}')
```

```text
amplitude 0.500000, gamma (1 - beta) = 0.500000
```

### Answer

Yes, exactly. Maxwell's theory was already relativistic: it was mechanics that had to change.

## Limits

Flat space-time. The numerical test checks one wave at one point; the general proof is the tensor form of (1).

## Exercises

1. Which two Maxwell equations are the inhomogeneous ones?
2. What is $\partial_\mu J^\mu=0$ in three-dimensional form?

### Solutions

1. Gauss and Ampère–Maxwell.
2. The continuity equation.

## Summary

- $\partial_\mu F^{\mu\nu}=\mu_0J^\nu$ and the identity.
- Same form in every inertial frame.
