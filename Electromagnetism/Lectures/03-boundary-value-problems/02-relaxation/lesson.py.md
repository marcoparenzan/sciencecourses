# 3.2 Laplace on a grid: relaxation

**Question.** When the shape is not simple, how is the potential computed?

**You need:** 2.5. **You get:** a numerical method for any boundary.

## The idea

Where there is no charge $\nabla^2V=0$. On a square grid the second differences give

$$V_{i,j} = \tfrac14\left(V_{i+1,j}+V_{i-1,j}+V_{i,j+1}+V_{i,j-1}\right) \tag{1}$$

Each point is the average of its neighbours. Start from any guess and replace each value by the average, over and over. **Over-relaxation** moves by $\omega$ times the correction, $1<\omega<2$, and is much faster.

An average is never above the largest neighbour: $V$ has no maximum or minimum inside.

## In the library

The equations are implemented once, in `MathemaSharp.Electromagnetics`; C# calls it directly, PySharp through the `electromagnetics` module.

`BoundaryValues.RelaxBox(n, bottom, top, left, right, tolerance, omega)` solves a square box and returns the grid and the number of sweeps; `Relax` takes any grid with fixed cells.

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

A square box with the top at 100 V and the other sides grounded.

```python
v, sweeps = em.BoundaryValues.RelaxBox(41, 0.0, 100.0, 0.0, 0.0, 1e-8, 1.85)
grid = np.linspace(0, 1, 41)
X, Y = np.meshgrid(grid, grid)
plt.figure(figsize=(6, 6))
plt.contour(X, Y, v, [10, 20, 30, 40, 50, 60, 70, 80, 90], colors=BLUE)
plt.gca().set_aspect('equal')
plt.title('equipotentials')
plt.show()
```

![Figure 1](lesson.py_images/cell-006-1.png)

## Compute

The speed of the two methods, and the value at the centre. By symmetry it is 25 V: four such problems add to a box at 100 V everywhere.

```python
for omega in (1.0, 1.5, 1.85):
    print(f'omega = {omega}: {em.BoundaryValues.RelaxBox(41, 0.0, 100.0, 0.0, 0.0, 1e-8, omega)[1]} sweeps')
print(f'centre {v[20, 20]:.3f} V')
check(abs(v[20, 20] - 25) < 1e-4, 'a quarter')
```

```text
omega = 1.0: 2769 sweeps
omega = 1.5: 958 sweeps
omega = 1.85: 183 sweeps
centre 25.000 V
```

### Answer

Put the potential on a grid and average until nothing changes. Any boundary can be handled, and over-relaxation saves most of the work.

## Limits

The error of (1) falls as the square of the grid step; at sharp corners it falls more slowly, because the field there is singular. An open region needs an artificial boundary.

## Exercises

1. Can a charge be held in stable equilibrium by electrostatic forces alone?
2. How would a charge density enter (1)?

### Solutions

1. No: $V$ has no minimum in empty space.
2. Add $\rho h^2/4\varepsilon_0$ to the average.

## Summary

- In empty space each value is the average of its neighbours.
- Relaxation solves Laplace for any boundary.
