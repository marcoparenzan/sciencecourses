# 26.7 Control systems

**Question.** Which feedback keeps an inverted pendulum upright?

**You need:** 15.6, 15.7, 14.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Model of the machine | state matrix A | linearisation |
| Is it stable? | A | eigenvalues (15.7) |
| Can it be steered? | [B AB A²B …] | rank (6.4) |
| Choose the behaviour | A − BK | eigenvalue placement |
| Estimate hidden states | observability matrix | rank and least squares (10.6) |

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
def cx(z, digits=4):
    """A complex number as a+bi, or a list of them, with at most this many decimals."""
    if np.ndim(z) > 0:
        return '[' + '  '.join(cx(v, digits) for v in np.asarray(z).flatten()) + ']'
    z = complex(z)
    re, im = num(z.real, digits), num(z.imag, digits)
    if im == '0':
        return re
    unit = 'i' if im == '1' else '-i' if im == '-1' else im + 'i'
    return unit if re == '0' else re + ('' if unit.startswith('-') else '+') + unit
def eig_sorted(A):
    """Eigenvalues (largest real part first) and unit eigenvectors, the largest component of each real and positive."""
    w, v = np.linalg.eig(np.array(A))
    w, v = np.array(w, dtype=complex), np.array(v, dtype=complex)
    order = sorted(range(len(w)), key=lambda k: (-round(w[k].real, 9), -w[k].imag))
    w, v = w[order], v[:, order]
    for j in range(v.shape[1]):
        size = np.abs(v[:, j])
        lead = v[int(np.argmax(size >= size.max() - 1e-9)), j]
        v[:, j] = v[:, j] * (lead.conjugate() / abs(lead))
    return w, v
```

```python
from scipy.linalg import expm
A = np.array([[0, 1], [9.81, 0]])
B = np.array([0, 1])
gain = np.array([13.81, 4])
Acl = A - np.outer(B, gain)
t = np.linspace(0, 3, 150)
start = np.array([0.1, 0])
plt.figure(figsize=(8, 4.5))
plt.plot(t, [min((expm(s * A) @ start)[0], 1.0) for s in t], color=ORANGE, linewidth=2, label='no control: falls')
plt.plot(t, [(expm(s * Acl) @ start)[0] for s in t], color=BLUE, linewidth=2, label='with feedback')
plt.xlabel('seconds'); plt.ylabel('angle, rad'); plt.ylim(-0.05, 0.6); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$x' = Ax + Bu, \qquad u = -Kx \;\Rightarrow\; x' = (A - BK)x \tag{1}$$

The pendulum has an eigenvalue $+\sqrt{9.81}$: unstable. With $K = (13.81, 4)$ both eigenvalues become $-2$.

## Compute

```python
open_loop = eig_sorted(A)[0]
closed_loop = eig_sorted(Acl)[0]
reach = np.column_stack([B, A @ B])
print(f'open loop   {cx(open_loop, 3)}')
print(f'closed loop {cx(closed_loop, 3)}')
print(f'rank of [B AB]: {np.linalg.matrix_rank(reach)}')
```

```text
open loop   [3.132  -3.132]
closed loop [-2  -2]
rank of [B AB]: 2
```

## Check

```python
check(open_loop[0].real > 3, 'unstable without control')
check(all(abs(z.real + 2) < 1e-4 for z in closed_loop), 'both at -2')
check(np.linalg.matrix_rank(reach) == 2, 'controllable')
print('stabilised')
```

```text
stabilised
```

### Answer

$u = -(13.81\,\theta + 4\,\theta')$.

## Limits

The model is the linearisation near the upright position; motors have limits and sensors have noise.
