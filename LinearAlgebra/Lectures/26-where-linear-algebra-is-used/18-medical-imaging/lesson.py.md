# 26.18 Tomography and medical imaging

**Question.** Can a picture be rebuilt from the sums along its lines?

**You need:** 9.3, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Computed tomography | rays × pixels | least squares, projections (9.3) |
| Magnetic resonance | Fourier matrix | inverse FFT (19.5) |
| Removing blur and noise | ill-conditioned matrix | truncated SVD (17.8) |
| Separating signals in recordings | mixing matrix | SVD (17.3) |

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
truth = np.array([0, 1, 0, 1, 3, 1, 0, 1, 2])                       # a 3 x 3 picture, row by row
rays = []

def ray(on):
    return np.array([1.0 if on(k // 3, k % 3) else 0.0 for k in range(9)])

for a in range(3):
    rays.append(ray(lambda i, j: i == a))
    rays.append(ray(lambda i, j: j == a))
for d in range(-2, 3):
    rays.append(ray(lambda i, j: i - j == d))
for d in range(5):
    rays.append(ray(lambda i, j: i + j == d))
sums = [r @ truth for r in rays]
x = np.zeros(9)
for sweep in range(500):
    for r, s in zip(rays, sums):
        x = x + (s - r @ x) / (r @ r) * r
plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); plt.imshow(truth.reshape(3, 3), extent=(0, 3, 0, 3), interpolation='nearest', aspect='auto', vmin=0, vmax=3); plt.axis('equal'); plt.title('object')
plt.subplot(1, 2, 2); plt.imshow(x.reshape(3, 3), extent=(0, 3, 0, 3), interpolation='nearest', aspect='auto', vmin=0, vmax=3); plt.axis('equal'); plt.title('from 16 line sums')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Each ray gives one equation $r_k^\mathsf{T}x = s_k$. **Kaczmarz's method** projects the current picture onto one of these hyperplanes after another:

$$x \leftarrow x + \frac{s_k - r_k^\mathsf{T}x}{|r_k|^2}\,r_k \tag{1}$$

## Compute

```python
print(f'{len(rays)} equations, {len(x)} unknowns, rank {np.linalg.matrix_rank(np.array(rays))}')
print(f'rebuilt {show(x, 3)}')
```

```text
16 equations, 9 unknowns, rank 9
rebuilt [0 1 0 1 3 1 0 1 2]
```

## Check

```python
check(np.linalg.norm(x - truth) < 1e-6, 'rebuilt')
print('the picture is recovered')
```

```text
the picture is recovered
```

### Answer

Yes, when the rays give as many independent equations as there are pixels.

## Limits

Real scans have millions of pixels and noisy data: one stops early or penalises rough pictures.
