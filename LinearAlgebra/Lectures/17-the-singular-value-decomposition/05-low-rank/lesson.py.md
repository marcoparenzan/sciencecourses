# 17.5 Best approximation of low rank

**Question.** Which rank-1 matrix is closest to $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 17.3. **You get:** the Eckart-Young theorem.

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
def showm(A, digits=4):
    """A matrix, one row per line, with the columns aligned."""
    A = np.asarray(A)
    if A.shape[1] == 0:
        return '[no columns]'
    text = [[num(x, digits) for x in row] for row in A]
    width = [max(len(row[j]) for row in text) for j in range(A.shape[1])]
    return '\n'.join('[ ' + '  '.join(t.rjust(w) for t, w in zip(row, width)) + ' ]' for row in text)
def svd_signed(A):
    """Thin SVD with a fixed choice of signs: the largest component of each left singular vector is positive."""
    U, S, Vt = np.linalg.svd(np.array(A, dtype=float), full_matrices=False)
    for j in range(len(S)):
        size = np.abs(U[:, j])
        if U[int(np.argmax(size >= size.max() - 1e-9)), j] < 0:
            U[:, j], Vt[j] = -U[:, j], -Vt[j]
    return U, S, Vt
```

```python
A = np.array([[3, 0], [4, 5]])
U, S, Vt = svd_signed(A)
A1 = S[0] * np.outer(U[:, 0], Vt[0])
t = np.linspace(0, 2 * np.pi, 200)
plt.figure(figsize=(6, 6))
for M, color, label in ((A, BLACK, 'A: an ellipse'), (A1, BLUE, 'A1: a segment')):
    image = M @ np.array([np.cos(t), np.sin(t)])
    plt.plot(image[0], image[1], color=color, linewidth=2, label=label)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

Keep the $k$ largest terms, $A_k = \sum_{i\le k}\sigma_i u_i v_i^\mathsf{T}$. No matrix of rank $k$ is closer:

$$\|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \cdots} \tag{1}$$

## Compute

```python
E = A - A1

def frobenius(M):
    return np.sqrt(np.sum(M * M))

print('A1 =\n' + showm(A1))
print(f'error {num(frobenius(E))}')
```

```text
A1 =
[ 1.5  1.5 ]
[ 4.5  4.5 ]
error 2.2361
```

## Check

```python
check(np.abs(A1 - np.array([[1.5, 1.5], [4.5, 4.5]])).max() < 1e-9, 'A1')
check(abs(frobenius(E) - np.sqrt(5)) < 1e-9, 'error is sigma 2')
rng = np.random.default_rng(5)
for i in range(2000):
    check(frobenius(A - np.outer(4 * rng.standard_normal(2), rng.standard_normal(2))) >= frobenius(E) - 1e-9, 'no random rank-1 does better')
print('best rank 1')
```

```text
best rank 1
```

### Answer

$\begin{bmatrix}1.5&1.5\\4.5&4.5\end{bmatrix}$, at distance $\sqrt5$.

## Limits

"Closest" refers to these norms. If $\sigma_k = \sigma_{k+1}$ the best $A_k$ is not unique.

## Exercises

1. Best rank-0 approximation and its error?
2. Error of $A_2$ here?

### Solutions

1. 0, with error $\sqrt{\sigma_1^2+\sigma_2^2}$.
2. 0.

## Summary

- Truncating the SVD is the best compression by rank.
