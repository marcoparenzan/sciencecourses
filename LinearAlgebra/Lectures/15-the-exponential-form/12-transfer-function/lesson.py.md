# 15.12 The transfer function is an eigenvalue

**Question.** Push a linear system with a sinusoid and, after a while, the same sinusoid comes out, only scaled and shifted. Why the same shape?

**You need:** 13.10, 15.6. **You get:** the transfer function $H(s)$ as the eigenvalue of the system on $e^{st}$.

## The picture

The system starts at rest and receives $u = \cos 2t$. After a short transient its output lies on a sinusoid of the same frequency, smaller and late.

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
```

```python
from scipy.linalg import expm
A = np.array([[0.0, 1], [-4, -5]])
B, C = np.array([0.0, 1]), np.array([2.0, 1])

# X = (sI - A)^-1 B
def state(s, a, b):
    return np.linalg.solve(s * np.eye(len(b)) - a, b.astype(complex))

def H(s, a, b, c):
    return c @ state(s, a, b)

t = np.linspace(0, 8, 401)
X = state(2j, A, B)
# from rest: x(t) = X e^st - e^At X
y = np.array([(C @ (X * np.exp(2j * q) - expm(q * A) @ X)).real for q in t])
steady = (H(2j, A, B, C) * np.exp(2j * t)).real
plt.figure(figsize=(8, 4))
plt.plot(t, np.cos(2 * t), color=GRAY, linewidth=1, label='input cos 2t')
plt.plot(t, y, color=BLUE, linewidth=2, label='output from rest')
plt.plot(t, steady, '--', color=ORANGE, label='H(2i) e^2it')
plt.xlabel('time'); plt.ylim(-1.2, 1.8); plt.grid(True); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Take $\dot x = Ax + Bu$, $y = Cx$, and the input $u = e^{st}$. Look for a state with the same shape, $x = X e^{st}$. The derivative only multiplies by $s$:

$$sX = AX + B \quad\Longrightarrow\quad X = (sI - A)^{-1}B \tag{1}$$

$$y = C X e^{st} = H(s)\, e^{st}, \qquad H(s) = C(sI - A)^{-1}B \tag{2}$$

The system takes $e^{st}$ and returns a multiple of it: $e^{st}$ is an **eigenfunction** (13.10) and the **transfer function** $H(s)$ is its eigenvalue.

From another initial state there is a transient, a combination of the modes (15.6):

$$x(t) = X e^{st} + e^{At}\big(x(0) - X\big) \tag{3}$$

With $s = i\omega$ and a real system, $\cos\omega t$ comes out as $|H(i\omega)|\cos(\omega t + \arg H(i\omega))$: the **frequency response**.

Two consequences. Two systems in series multiply their $H$, in parallel they add them. And if the state is written in another basis, $x = Tz$, then

$$CT\,(sI - T^{-1}AT)^{-1}\,T^{-1}B = C(sI - A)^{-1}B \tag{4}$$

$H$ does not depend on the coordinates chosen for the state (8.3).

## Compute

```python
H1 = H(1, A, B, C)
Hw = H(2j, A, B, C)
# two copies in series: the output of the first is the input of the second
A2 = np.array([[0.0, 1, 0, 0], [-4, -5, 0, 0], [0, 0, 0, 1], [2, 1, -4, -5]])
series = H(1, A2, np.array([0, 1, 0, 0]), np.array([0, 0, 2, 1]))
# another basis for the state
T = np.array([[1.0, 1], [0, 1]])
Ti = np.linalg.inv(T)
other = H(1, Ti @ A @ T, Ti @ B, C @ T)
print(f'H(1)  = {cx(H1)}')
print(f'H(2i) = {cx(Hw)}')
print(f'gain {num(abs(Hw))}, phase {num(np.degrees(np.angle(Hw)))} degrees')
print(f'two in series: H(1) = {cx(series)}')
print(f'in another basis: H(1) = {cx(other)}')
```

```text
H(1)  = 0.3
H(2i) = 0.2-0.2i
gain 0.2828, phase -45 degrees
two in series: H(1) = 0.09
in another basis: H(1) = 0.3
```

## Check

```python
check(abs(H1 - 3 / 10) < 1e-12, '(s+2)/((s+1)(s+4)) at s = 1')
check(abs(series - H1 * H1) < 1e-12, 'series multiply')
check(abs(other - H1) < 1e-12, 'no coordinates')
check(abs(y[-1] - steady[-1]) < 1e-3, 'the transient has gone')
print('H(s) is the eigenvalue of the system on e^st')
```

```text
H(s) is the eigenvalue of the system on e^st
```

### Answer

Because $e^{st}$ is an eigenfunction of every linear system with constant coefficients. At $\omega = 2$ the output is $0.283$ times as large and $45°$ late.

## Limits

The steady output is reached only if the transient dies, that is if the eigenvalues of $A$ have negative real part. At a pole $sI - A$ has no inverse and (1) has no answer (15.13).

## Exercises

1. What comes out, after a while, for the constant input $u = 1$?
2. Two copies of the system in parallel: $H(1)$?

### Solutions

1. $H(0) = 2/4 = 0.5$.
2. $0.3 + 0.3 = 0.6$.

## Summary

- $e^{st}$ in, $H(s)e^{st}$ out: the transfer function is an eigenvalue.
