# 26.17 Positioning and surveying

**Question.** Where is a receiver whose distances from three beacons are known?

**You need:** 10.6, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Satellite and radio positioning | Jacobian of the distances | repeated least squares (10.6) |
| Adjusting a survey network | design matrix | weighted least squares (10.7) |
| Camera calibration | homogeneous system | SVD null vector (17.4) |
| Tracking a moving object | state and covariance | Kalman filter |

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
def num(x, digits=4):
    """A number with at most this many decimals."""
    text = f'{float(x) + 0.0:.{digits}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text
def show(v, digits=None):
    """A vector on one line: four decimals, or at most this many."""
    values = np.asarray(v).flatten()
    if digits is None:
        return '[' + ' '.join(f'{float(x) + 0.0:.4f}' for x in values) + ']'
    return '[' + ' '.join(num(x, digits) for x in values) + ']'
def circle(radius=1, centre=(0, 0), color=GRAY, width=1):
    t = np.linspace(0, 2 * np.pi, 241)
    plt.plot(centre[0] + radius * np.cos(t), centre[1] + radius * np.sin(t), color=color, linewidth=width)
```

```python
beacons = np.array([[0, 0], [10, 0], [0, 10]])
truth = np.array([3, 4])
measured = np.linalg.norm(truth - beacons, axis=1)
p = np.array([8.0, 8.0])
path = [p]
for k in range(6):
    J = np.array([(p - b) / np.linalg.norm(p - b) for b in beacons])
    r = measured - np.linalg.norm(p - beacons, axis=1)
    p = p + np.linalg.solve(J.T @ J, J.T @ r)
    path.append(p)
path = np.array(path)
plt.figure(figsize=(6, 6))
for b, d in zip(beacons, measured):
    circle(d, b)
    plt.plot([b[0]], [b[1]], 'o', color=BLACK, markersize=8)
plt.plot(path[:, 0], path[:, 1], 'o-', color=BLUE, label='iterations')
plt.axis('equal'); plt.xlim(-2, 12); plt.ylim(-2, 12); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Linearise the distances about the current guess and solve in the least squares sense:

$$J\,\delta = r, \qquad J^\mathsf{T}J\,\delta = J^\mathsf{T} r \tag{1}$$

The rows of $J$ are the unit vectors from the beacons to the guess.

## Compute

```python
print(f'distances {show(measured, 3)}')
print(f'position {show(p, 6)}')
```

```text
distances [5 8.062 6.708]
position [3 4]
```

## Check

```python
check(np.linalg.norm(p - truth) < 1e-9, 'found (3, 4)')
print('located')
```

```text
located
```

### Answer

At $(3, 4)$, where the three circles meet.

## Limits

Real measurements have noise, and satellite receivers must also solve for the error of their own clock: one more unknown.
