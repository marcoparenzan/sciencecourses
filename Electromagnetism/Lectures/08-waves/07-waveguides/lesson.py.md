# 8.7 Waveguides

**Question.** Can a wave travel inside a hollow metal pipe, with no second conductor?

**You need:** 8.2, 4.2. **You get:** modes and cut-off.

## The idea

On a perfect conductor the tangential $E$ vanishes. In a rectangular pipe $a\times b$ this allows only certain patterns across it, the **modes** $(m,n)$. Each travels only above its **cut-off**

$$f_{mn}=\frac c2\sqrt{\left(\frac ma\right)^2+\left(\frac nb\right)^2} \tag{1}$$

with guide wavelength $\lambda_g=c/f\sqrt{1-(f_c/f)^2}$ and group speed $c\sqrt{1-(f_c/f)^2}$. The lowest, TE10, has $E_y\propto\sin(\pi x/a)$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Waveguides.Cutoff`, `GuideWavelength`, `GroupSpeed` and `Te10`.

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

The WR-90 guide of microwave laboratories, 22.86 mm by 10.16 mm.

```python
a, b = 0.02286, 0.01016
for m, n in ((1, 0), (2, 0), (0, 1), (1, 1)):
    print(f'mode ({m},{n}): cut-off {em.Waveguides.Cutoff(m, n, a, b) / 1e9:.2f} GHz')
fc = em.Waveguides.Cutoff(1, 0, a, b)
print(f'at 10 GHz: guide wavelength {em.Waveguides.GuideWavelength(10e9, fc) * 1000:.1f} mm (in free space {em.Waves.Wavelength(10e9) * 1000:.1f} mm), group speed {em.Waveguides.GroupSpeed(10e9, fc) / C0:.3f} c')
```

```text
mode (1,0): cut-off 6.56 GHz
mode (2,0): cut-off 13.11 GHz
mode (0,1): cut-off 14.75 GHz
mode (1,1): cut-off 16.15 GHz
at 10 GHz: guide wavelength 39.7 mm (in free space 30.0 mm), group speed 0.755 c
```

## The picture

The TE10 field seen from above.

```python
across = np.linspace(0, a, 30)
along = np.linspace(0, 0.12, 120)
Z = np.array([[em.Waveguides.Te10(x, s, 0.0, a, 10e9) for s in along] for x in across])
X, Y = np.meshgrid(along, across)
plt.figure(figsize=(10, 4))
plt.contour(X, Y, Z, [-0.75, -0.5, -0.25, 0.25, 0.5, 0.75], colors=BLUE)
plt.xlabel('z (m)')
plt.ylabel('x (m)')
plt.show()
check(abs(em.Waveguides.Te10(0.0, 0.03, 0.0, a, 10e9)) < 1e-12 and abs(em.Waveguides.Te10(a, 0.03, 0.0, a, 10e9)) < 1e-12, 'zero on the walls')
```

![Figure 1](lesson.py_images/cell-008-1.png)

### Answer

Yes, above the cut-off of a mode. A single conductor cannot carry a static-like (TEM) wave, but its modes carry microwaves with little loss.

## Limits

Perfectly conducting walls. Real ones dissipate a little. Between 6.6 and 13 GHz only one mode travels in this guide, which is how it is used.

## Exercises

1. What happens below cut-off?
2. Why choose $b$ about half of $a$?

### Solutions

1. The field decays along the guide.
2. To keep the next modes far away while carrying as much power as possible.

## Summary

- Modes $(m,n)$ with a cut-off frequency.
- Only the lowest travels in the useful band.
