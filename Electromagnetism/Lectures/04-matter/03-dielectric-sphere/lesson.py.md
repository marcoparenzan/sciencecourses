# 4.3 A dielectric sphere in a field

**Question.** What is the field inside a glass bead placed between the plates of a large capacitor?

**You need:** 4.1, 3.4. **You get:** the uniform inner field and the induced dipole.

## The idea

Solve Laplace inside and outside with $l=1$ terms and join them: the potential and the normal component of $\vec D$ are continuous. The field inside turns out **uniform**:

$$E_{in}=\frac{3}{\varepsilon_r+2}\,E_0 \tag{1}$$

Outside, the sphere looks like a dipole of moment $p=4\pi\varepsilon_0a^3\dfrac{\varepsilon_r-1}{\varepsilon_r+2}E_0$.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`Dielectrics.FieldInSphere(E0, εr)` is (1); `Electrostatics.DipoleField` adds the dipole to the applied field outside.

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

```python
for er in (1, 4, 80, 1e9):
    print(f'eps_r = {er:g}: E inside / E0 = {em.Dielectrics.FieldInSphere(1.0, er):.6f}')
```

```text
eps_r = 1: E inside / E0 = 1.000000
eps_r = 4: E inside / E0 = 0.500000
eps_r = 80: E inside / E0 = 0.036585
eps_r = 1e+09: E inside / E0 = 0.000000
```

## The picture

$\varepsilon_r=6$, radius 1: the lines are drawn into the sphere.

```python
a, er = 1, 6
moment = (4 * np.pi * EPS0 * (er - 1) / (er + 2), 0, 0)
inner = em.Dielectrics.FieldInSphere(1.0, er)

def F(p):
    return V(inner, 0) if norm(p) < a else V(1, 0) + em.Electrostatics.DipoleField(moment, p)

def trace(y0, step=0.03):
    p, xs, ys = V(-2.99, y0), [], []
    while abs(p[0]) <= 3 and abs(p[1]) <= 3 and len(xs) < 400:
        xs.append(p[0])
        ys.append(p[1])
        f = F(p)
        g = F(p + step / 2 * f / norm(f))
        p = p + step * g / norm(g)
    return xs, ys

t = np.linspace(0, 2 * np.pi, 241)
plt.figure(figsize=(7, 7))
for y0 in np.arange(-2.4, 2.41, 0.4):
    plt.plot(*trace(y0), color=BLUE, linewidth=1.2)
plt.plot(a * np.cos(t), a * np.sin(t), color=ORANGE, linewidth=2)
frame(3)
plt.show()
```

![Figure 1](lesson.py_images/cell-008-1.png)

## Check

On the surface the normal $D$ and the tangential $E$ agree from both sides.

```python
normal = V(np.cos(0.7), np.sin(0.7))
outside, inside = F(normal * 1.0000001), F(normal * 0.9999999)
tangent = V(-normal[1], normal[0])
print(f'D normal: out {np.dot(outside, normal):.5f}, in {er * np.dot(inside, normal):.5f}')
print(f'E tangent: out {np.dot(outside, tangent):.5f}, in {np.dot(inside, tangent):.5f}')
check(abs(np.dot(outside, normal) - er * np.dot(inside, normal)) < 1e-5 and abs(np.dot(outside, tangent) - np.dot(inside, tangent)) < 1e-5, 'boundary conditions')
```

```text
D normal: out 1.72089, in 1.72089
E tangent: out -0.24158, in -0.24158
```

### Answer

Uniform, and weaker than the applied field by $3/(\varepsilon_r+2)$. For a very large $\varepsilon_r$ it goes to zero and the outside field becomes that of a metal sphere.

## Limits

The applied field must be uniform over the sphere. Only spheres and ellipsoids give a uniform inner field.

## Exercises

1. The field in a spherical **bubble** inside a dielectric?
2. The field in a water droplet ($\varepsilon_r=80$)?

### Solutions

1. $3\varepsilon_rE_0/(2\varepsilon_r+1)$: larger than $E_0$.
2. About $3.7\%$ of $E_0$.

## Summary

- Inside: $3E_0/(\varepsilon_r+2)$, uniform.
- Outside: applied field plus a dipole.
