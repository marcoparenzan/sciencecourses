# 9.2 Electric dipole radiation

**Question.** How much power does an oscillating dipole send away, and in which directions?

**You need:** 9.1, 7.7. **You get:** the dipole pattern and the fourth power of the frequency.

## The idea

A dipole $p_0\cos\omega t$ much smaller than the wavelength gives far away

$$E_\theta=-\frac{\mu_0p_0\omega^2}{4\pi}\frac{\sin\theta}{r}\cos\omega(t-r/c), \qquad \langle P\rangle=\frac{\mu_0p_0^2\omega^4}{12\pi c} \tag{1}$$

Nothing along the axis, most at the equator. The power grows as $\omega^4$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Radiation.DipoleFarField`, `DipolePower` and `LienardWiechert`.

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

The power pattern $\sin^2\theta$, axis of the dipole vertical.

```python
th = np.linspace(0, 2 * np.pi, 361)
plt.figure(figsize=(6, 6))
plt.plot(np.sin(th) ** 2 * np.sin(th), np.sin(th) ** 2 * np.cos(th), color=BLUE, linewidth=2)
plt.gca().set_aspect('equal')
plt.title('power per solid angle')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Check

Integrate the Poynting flux of the far field over a large sphere. Then compare the far field with the exact one of the oscillating charge.

```python
p0, w, r = 1e-12, 2 * np.pi * 1e9, 100
h = np.pi / 2000
angles = (np.arange(2000) + 0.5) * h
e = np.array([em.Radiation.DipoleFarField(p0, w, r, a, r / C0) for a in angles])
total = np.sum(e ** 2 / (2 * MU0 * C0) * 2 * np.pi * r * r * np.sin(angles) * h)
print(f'flux {total * 1e6:.4f} uW, formula {em.Radiation.DipolePower(p0, w) * 1e6:.4f} uW')
check(abs(total / em.Radiation.DipolePower(p0, w) - 1) < 1e-5, 'total power')
```

```text
flux 173291.6018 uW, formula 173291.6018 uW
```

The sky: blue light has a higher frequency than red, and air molecules are small dipoles driven by sunlight.

```python
print(f'450 nm scatters {em.Radiation.DipolePower(p0, 2 * np.pi * C0 / 450e-9) / em.Radiation.DipolePower(p0, 2 * np.pi * C0 / 700e-9):.1f} times as much as 700 nm')
```

```text
450 nm scatters 5.9 times as much as 700 nm
```

### Answer

$\mu_0p_0^2\omega^4/12\pi c$, mostly sideways and none along the axis. The $\omega^4$ makes the sky blue.

## Limits

Dipole much smaller than the wavelength, observer much farther than the wavelength. A long antenna needs the next lesson.

## Exercises

1. Why is the light of the sky polarised?
2. How does the power change if $\omega$ doubles?

### Solutions

1. At 90° from the Sun a dipole driven across the line of sight radiates one polarisation.
2. Sixteen times.

## Summary

- $\sin^2\theta$ pattern.
- $P\propto p_0^2\omega^4$.
