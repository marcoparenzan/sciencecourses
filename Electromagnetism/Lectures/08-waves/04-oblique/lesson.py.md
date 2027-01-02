# 8.4 Oblique incidence: Snell, Brewster and total reflection

**Question.** Light hits glass at an angle. Why do polarising glasses cut the glare from water?

**You need:** 8.3, 4.2. **You get:** Fresnel's coefficients and the two special angles.

## The idea

Matching the fields on the whole surface at all times forces **Snell's law** $n_1\sin\theta_1=n_2\sin\theta_2$. The amplitudes depend on the polarisation: **s** with $E$ perpendicular to the plane of incidence, **p** with $E$ in it:

$$r_s=\frac{n_1\cos\theta_1-n_2\cos\theta_2}{n_1\cos\theta_1+n_2\cos\theta_2}, \qquad r_p=\frac{n_2\cos\theta_1-n_1\cos\theta_2}{n_2\cos\theta_1+n_1\cos\theta_2} \tag{1}$$

$r_p=0$ at the **Brewster angle** $\tan\theta_B=n_2/n_1$. Going into a thinner medium, beyond $\sin\theta_c=n_2/n_1$ the reflection is total.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waves.Fresnel(θ, n1, n2)` returns $(r_s, r_p, t_s, t_p)$ as complex numbers; `Snell`, `Brewster`, `Critical` give the angles.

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

Reflected intensity from air on water, $n=1.33$.

```python
degrees = np.linspace(0, 89.9, 300)
values = [em.Waves.Fresnel(d * np.pi / 180, 1, 1.33) for d in degrees]
plt.figure(figsize=(8, 4))
plt.plot(degrees, [np.sum(v[0] ** 2) for v in values], color=BLUE, linewidth=2, label='s')
plt.plot(degrees, [np.sum(v[1] ** 2) for v in values], color=ORANGE, linewidth=2, label='p')
plt.xlabel('angle of incidence (degrees)')
plt.ylabel('reflected fraction')
plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

```python
brewster, critical = em.Waves.Brewster(1.0, 1.33), em.Waves.Critical(1.33, 1.0)
print(f'Brewster angle {brewster * 180 / np.pi:.2f} degrees, critical angle from water {critical * 180 / np.pi:.2f} degrees')
rs, rp, ts, tp = em.Waves.Fresnel(brewster, 1, 1.33)
print(f'at Brewster: R_s = {np.sum(rs ** 2):.4f}, R_p = {np.sum(rp ** 2):.4f}')
rs2, rp2, ts2, tp2 = em.Waves.Fresnel(1.0, 1.33, 1)
print(f'1 rad from inside water: |r_s| = {norm(rs2):.3f}, |r_p| = {norm(rp2):.3f}')
check(norm(rp) < 1e-12 and abs(norm(rs2) - 1) < 1e-12, 'Brewster and total reflection')
```

```text
Brewster angle 53.06 degrees, critical angle from water 48.75 degrees
at Brewster: R_s = 0.0771, R_p = 0.0000
1 rad from inside water: |r_s| = 1.000, |r_p| = 1.000
```

### Answer

Near the Brewster angle the reflected light is almost entirely s-polarised: a filter that passes the other direction removes the glare.

## Limits

Flat, non-magnetic, lossless media. Beyond the critical angle a field still penetrates about a wavelength (the evanescent wave), used by optical couplers.

## Exercises

1. What fraction does water reflect at normal incidence?
2. The critical angle of glass, $n=1.5$, in air?

### Solutions

1. $((1.33-1)/(1.33+1))^2=0.02$.
2. $41.8^\circ$.

## Summary

- Snell from matching phases, Fresnel from matching fields.
- Brewster: no p reflection. Beyond critical: total reflection.
