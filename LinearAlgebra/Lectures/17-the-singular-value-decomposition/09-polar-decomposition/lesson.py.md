# 17.9 Polar decomposition

**Question.** What is the closest rotation to $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?

**You need:** 17.3, 12.5. **You get:** $A = QP$, the matrix version of $re^{i\theta}$.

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
A = np.array([[1, 1], [0, 1]])
U, S, Vt = svd_signed(A)
Q = U @ Vt
P = Vt.T @ np.diag(S) @ Vt
square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
plt.figure(figsize=(6, 6))
for M, color, label in ((np.eye(2), GRAY, 'square'), (P, BLUE, 'P: stretched'), (A, ORANGE, 'Q P: then turned')):
    image = M @ square
    plt.fill(image[0], image[1], color=color, alpha=0.3, label=label)
plt.axis('equal'); plt.grid(True); plt.legend(loc='upper left')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$A = U\Sigma V^\mathsf{T} = \underbrace{(UV^\mathsf{T})}_{Q}\ \underbrace{(V\Sigma V^\mathsf{T})}_{P} \tag{1}$$

$Q$ orthogonal, $P = \sqrt{A^\mathsf{T}A}$ symmetric and not negative. $Q$ is the orthogonal matrix closest to $A$.

## Compute

```python
print('Q =\n' + showm(Q))
print('P =\n' + showm(P))
print(f'turn of Q: {num(np.degrees(np.arctan2(Q[1, 0], Q[0, 0])), 2)} degrees')
```

```text
Q =
[  0.8944  0.4472 ]
[ -0.4472  0.8944 ]
P =
[ 0.8944  0.4472 ]
[ 0.4472  1.3416 ]
turn of Q: -26.57 degrees
```

## Check

```python
check(np.abs(Q @ P - A).max() < 1e-9, 'A = QP')
w, E = np.linalg.eigh(A.T @ A)
root = E @ np.diag(np.sqrt(w)) @ E.T
check(np.abs(root - P).max() < 1e-9, 'P = sqrt(A^T A)')
check(abs(np.degrees(np.arctan2(Q[1, 0], Q[0, 0])) + np.degrees(np.arctan(0.5))) < 1e-9, 'turn of -26.57')
print('closest rotation')
```

```text
closest rotation
```

### Answer

The turn by $-\arctan\tfrac12 \approx -26.57^\circ$.

## Limits

If $\det A < 0$, $Q$ contains a mirror.

## Exercises

1. Polar decomposition of a positive definite matrix?
2. For the complex number $z$?

### Solutions

1. $Q = I$.
2. $e^{i\arg z}\cdot|z|$.

## Summary

- Any matrix is a symmetric stretch followed by a rotation or mirror.
