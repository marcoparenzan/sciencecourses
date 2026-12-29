# 26.5 Robotics

**Question.** Which joint angles bring the tip of a two-link arm to the point (1, 1.2)?

**You need:** 2.2, 13.1, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Position of the tool | chain of homogeneous matrices | composition (3.1) |
| Joint speeds for a wanted tip speed | Jacobian | solve or pseudoinverse (17.7) |
| Positions where the arm locks | determinant of the Jacobian | determinant (11.2) |
| Sensor fusion | covariance matrices | weighted least squares (10.6) |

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
```

```python
def tip(q):
    return np.array([np.cos(q[0]) + np.cos(q[0] + q[1]), np.sin(q[0]) + np.sin(q[0] + q[1])])

q = np.array([0.3, 1.0])
target = np.array([1, 1.2])
poses = [q]
for k in range(6):
    J = np.array([[-np.sin(q[0]) - np.sin(q[0] + q[1]), -np.sin(q[0] + q[1])],
                  [np.cos(q[0]) + np.cos(q[0] + q[1]), np.cos(q[0] + q[1])]])
    q = q + np.linalg.solve(J, target - tip(q))
    poses.append(q)
plt.figure(figsize=(6, 6))
for pose, color in ((poses[0], GRAY), (poses[1], ORANGE), (poses[-1], BLUE)):
    end = tip(pose)
    plt.plot([0, np.cos(pose[0]), end[0]], [0, np.sin(pose[0]), end[1]], 'o-', color=color, linewidth=3)
plt.plot([1], [1.2], 'x', color=BLACK, markersize=12, label='target')
plt.axis('equal'); plt.xlim(-0.5, 2); plt.ylim(-0.3, 2.2); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

The tip is not a linear function of the angles, but small changes are:

$$\delta p = J(q)\,\delta q, \qquad \det J = \sin q_2 \tag{1}$$

for unit links. Solve (1) for $\delta q$, move, repeat (Newton's method).

## Compute

```python
print(f'angles {num(np.degrees(q[0]), 2)} and {num(np.degrees(q[1]), 2)} degrees')
print(f'tip {show(tip(q), 6)}')
```

```text
angles 11.55 and 77.29 degrees
tip [1 1.2]
```

## Check

```python
check(np.linalg.norm(tip(q) - target) < 1e-9, 'on target')
print('six linear systems')
```

```text
six linear systems
```

### Answer

About $11^\circ$ and $77^\circ$: each step solves a $2\times2$ system.

## Limits

There are two solutions (elbow up or down), and none outside reach; near a straight arm the Jacobian is singular.
