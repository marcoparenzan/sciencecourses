# 26.3 Images

**Question.** How are the edges of a picture found?

**You need:** 2.1, 17.6, 19.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Blur, sharpen, edges | convolution matrix | circulant maps (19.6) |
| Compression | pixel matrix | SVD and cosine transform (17.6, 19.8) |
| Removing motion blur | blur matrix | least squares, pseudoinverse (17.7) |
| Recognising faces | one column per picture | principal components (17.5) |

## The picture

```python
# Helpers of this lesson
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GRAY, BLACK = '#2a78d6', '#eb6834', '#1b9e5a', '#8c8c8c', '#000000'
def check(condition, what):
    if not condition:
        raise AssertionError('check failed: ' + what)
```

```python
n = 40
P = np.zeros((n, n))
P[8:30, 10:32] = 1
D = np.zeros((n, n))                       # difference of neighbours
for i in range(n):
    D[i, i] = -1
    if i + 1 < n:
        D[i, i + 1] = 1
across = P @ D.T
down = D @ P
edges = np.sqrt(across * across + down * down)
plt.figure(figsize=(9, 4.5))
plt.subplot(1, 2, 1); plt.imshow(P, extent=(0, n, 0, n), interpolation='nearest', aspect='auto'); plt.axis('equal'); plt.title('picture P')
plt.subplot(1, 2, 2); plt.imshow(edges, extent=(0, n, 0, n), interpolation='nearest', aspect='auto'); plt.axis('equal'); plt.title('edges')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

With $D$ the matrix of differences of neighbouring samples, differences down the columns are $DP$ and along the rows $PD^\mathsf{T}$. The edge strength is $\sqrt{(DP)^2 + (PD^\mathsf{T})^2}$, entry by entry. The first step is linear, the second is not.

## Compute

```python
print(f'pixels: {n * n}, pixels on an edge: {int(np.sum(edges > 0.5))}')
print(f'rank of the picture: {np.linalg.matrix_rank(P)}')
```

```text
pixels: 1600, pixels on an edge: 87
rank of the picture: 1
```

## Check

```python
check(edges[18, 20] == 0 and edges[18, 9] > 0.5 and edges[7, 20] > 0.5, 'zero inside, large on the border')
check(np.linalg.matrix_rank(P) == 1, 'a rectangle has rank 1')
print('edges found')
```

```text
edges found
```

### Answer

By differences of neighbouring pixels, which are matrix products; where the picture is flat they are zero.

## Limits

Differences amplify noise, so real detectors smooth first.
