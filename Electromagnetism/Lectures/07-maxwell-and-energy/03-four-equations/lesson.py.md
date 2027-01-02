# 7.3 The four equations together

**Question.** Can one solution be checked against all four equations at once?

**You need:** 2.3, 5.2, 6.2, 7.2. **You get:** Maxwell's equations verified on a wave in empty space.

## The idea

In empty space ($\rho=0$, $\vec J=0$):

$$\nabla\cdot\vec E=0,\quad\nabla\cdot\vec B=0,\quad\nabla\times\vec E=-\frac{\partial\vec B}{\partial t},\quad\nabla\times\vec B=\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t} \tag{1}$$

A candidate solution, a wave travelling along $x$:

$$\vec E = E_0\cos(kx-\omega t)\,\hat y,\qquad\vec B=\frac{E_0}{c}\cos(kx-\omega t)\,\hat z,\qquad\omega = ck \tag{2}$$

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Maxwell.Residuals(E, B, rho, J, p, t, dx, dt)` returns how much each of the four equations is violated; `Fields.PlaneWave` is (2).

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

$E_y$ and $cB_z$ along $x$, at two times ($\lambda = 2\pi$ m).

```python
E, B = em.Fields.PlaneWave(1.0, 1.0)
x = np.linspace(0, 4 * np.pi, 241)
points = np.stack([x, x * 0, x * 0], axis=-1)
plt.figure(figsize=(8, 4))
plt.plot(x, E(points, 0)[:, 1], color=BLUE, linewidth=2, label='t = 0')
plt.plot(x, E(points, 1.2 / C0)[:, 1], color=ORANGE, linewidth=2, label='t = 4 ns')
plt.xlabel('x (m)')
plt.ylabel('E_y / E0 = c B_z / E0')
plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

At one point and time: the two divergences, and each curl beside its time derivative. $k = 1$ rad/m, $E_0 = 1$ V/m.

```python
at = (0.7, 0.2, -0.4)
time, dt = 2e-9, 1e-5 / C0
gauss_e, gauss_b, faraday, ampere = em.Maxwell.Residuals(E, B, 0.0, (0, 0, 0), at, time, 1e-5, dt)
curl_e = em.VectorCalculus.Curl(em.Fields.At(E, time), at)
print(f'div E = {abs(gauss_e):.6f}, div B = {abs(gauss_b):.6f}')
print(f'(curl E)z = {curl_e[2]:.6f}')
print(f'curl E + dB/dt = {norm(faraday):.6f}, c (curl B - mu0 eps0 dE/dt) = {norm(ampere) * C0:.6f}')
```

```text
div E = 0.000000, div B = 0.000000
(curl E)z = -0.100246
curl E + dB/dt = 0.000000, c (curl B - mu0 eps0 dE/dt) = 0.000000
```

## Check

The speed in (2) is not free: $c = 1/\sqrt{\mu_0\varepsilon_0}$.

```python
print(f'1 / sqrt(mu0 eps0) = {em.Waves.Speed(MU0, EPS0):.0f} m/s')
check(norm(faraday) < 1e-8 and norm(ampere) * C0 < 1e-6, 'Faraday and Ampere-Maxwell')
```

```text
1 / sqrt(mu0 eps0) = 299792458 m/s
```

### Answer

The wave (2) satisfies all four equations: both divergences are zero, and each curl equals its time derivative, provided the speed is $1/\sqrt{\mu_0\varepsilon_0}$. Measured constants of electricity and magnetism give the speed of light.

## Limits

One example verifies that it is a solution, not that the equations are right: that is what experiments do. A true plane wave fills all space, which no source makes.

## Exercises

1. What must change in (2) for the wave to travel towards $-x$?
2. Frequency of the wave with $k = 1$ rad/m?

### Solutions

1. $\cos(kx+\omega t)$ and $\vec B$ of opposite sign.
2. $f = ck/2\pi \approx 47.7$ MHz.

## Summary

- Four equations, two with sources, two with time derivatives.
- In empty space they support waves at speed $c$.
