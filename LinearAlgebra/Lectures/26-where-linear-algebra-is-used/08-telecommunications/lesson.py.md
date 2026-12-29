# 26.8 Telecommunications

**Question.** Two antennas send, two receive, and the signals mix. How are they separated?

**You need:** 5.1, 12.9, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Several antennas (MIMO) | complex channel matrix | solve, SVD (17.3) |
| Sharing frequencies (OFDM) | Fourier matrix | FFT (19.5) |
| Orthogonal codes for many users | orthogonal matrix | projection (10.1) |
| Channel equalisation | convolution matrix | least squares (10.6) |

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
```

```python
H = np.array([[1, 0.5j], [0.4j, 0.9]])
sent = np.array([1 + 1j, -1 + 1j])
rng = np.random.default_rng(8)
noise = np.array([rng.standard_normal() + 1j * rng.standard_normal() for k in range(2)])
received = H @ sent + 0.05 * noise
recovered = np.linalg.solve(H, received)
plt.figure(figsize=(6, 6))
plt.plot(sent.real, sent.imag, 'o', color=BLACK, markersize=10, label='sent')
plt.plot(received.real, received.imag, 'x', color=ORANGE, markersize=10, label='received')
plt.plot(recovered.real, recovered.imag, 'x', color=BLUE, markersize=8, label='recovered')
plt.axis('equal'); plt.xlim(-2.5, 2.5); plt.ylim(-2.5, 2.5); plt.grid(True); plt.legend(loc='lower right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$y = Hx + \text{noise} \tag{1}$$

with complex entries: each path attenuates and shifts the phase. If $H$ is known, solve; the noise is amplified by at most the condition number of $H$.

## Compute

```python
print(f'recovered {cx(recovered, 2)}')
decided = np.sign(recovered.real) + 1j * np.sign(recovered.imag)
print(f'decided   {cx(decided)}')
```

```text
recovered [0.92+0.98i  -1.09+1.02i]
decided   [1+i  -1+i]
```

## Check

```python
check(np.abs(decided - sent).max() == 0, 'all symbols right')
print('two streams on the same frequency')
```

```text
two streams on the same frequency
```

### Answer

By solving the $2\times2$ complex system and then rounding to the nearest symbol.

## Limits

The channel must be estimated, it changes in time, and with nearly parallel columns the two streams cannot be told apart.
