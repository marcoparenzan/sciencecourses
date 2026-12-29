# 19.8 Cosine transform and image compression

**Question.** How well is an $8\times8$ block described by a few of its cosine coefficients?

**You need:** 19.4, 17.6. **You get:** the idea inside picture compression.

## The picture

The 64 patterns of the basis, each a product of two sampled cosines.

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
```

```python
D = np.array([[np.sqrt((1.0 if k == 0 else 2.0) / 8) * np.cos(np.pi * (j + 0.5) * k / 8) for j in range(8)] for k in range(8)])
plt.figure(figsize=(7, 7))
sheet = np.zeros((71, 71))
for u in range(8):
    for v in range(8):
        sheet[u * 9:u * 9 + 8, v * 9:v * 9 + 8] = np.outer(D[u], D[v])
plt.imshow(sheet, extent=(0, 71, 0, 71), interpolation='nearest', aspect='auto')
for g in range(1, 8):
    e = 9 * g - 1
    plt.fill([e, e + 1, e + 1, e], [0, 0, 71, 71], color='#ffffff')
    plt.fill([0, 71, 71, 0], [71 - e - 1, 71 - e - 1, 71 - e, 71 - e], color='#ffffff')
plt.axis('equal'); plt.title('the 64 cosine patterns')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With the orthogonal matrix $D$ of sampled cosines, a block $B$ has coefficients

$$C = DBD^\mathsf{T}, \qquad B = D^\mathsf{T}CD \tag{1}$$

Smooth blocks have their weight in the few low-frequency entries.

## Compute

```python
B = np.array([[100 + 10 * i + 5 * j + (20 if i > 4 and j > 4 else 0) for j in range(8)] for i in range(8)])
C = D @ B @ D.T

def error(keep):
    K = np.zeros((8, 8))
    K[:keep, :keep] = C[:keep, :keep]
    back = D.T @ K @ D
    return np.sqrt(np.sum((back - B) ** 2) / 64)

for keep in (1, 2, 4, 8):
    print(f'{keep * keep:2d} coefficients: rms error {num(error(keep), 3)}')
```

```text
 1 coefficients: rms error 30.258
 4 coefficients: rms error 4.531
16 coefficients: rms error 2.943
64 coefficients: rms error 0
```

## Check

```python
check(np.abs(D @ D.T - np.eye(8)).max() < 1e-12, 'orthogonal')
check(error(8) < 1e-9 and error(4) < error(2) and error(4) < 4, 'few coefficients are enough')
print('most of the block in a few numbers')
```

```text
most of the block in a few numbers
```

### Answer

With 16 of the 64 coefficients the error is a few grey levels out of 255.

## Limits

Real formats also quantise the coefficients and code them compactly; sharp edges suffer most.

## Exercises

1. What is $C_{00}$?
2. Why cosines and not the DFT?

### Solutions

1. Eight times the mean of the block.
2. Cosines avoid the jump a periodic extension would create at the edges.

## Summary

- A good basis puts the information in few coordinates.
