# 21.6 PageRank

**Question.** How is a ranking computed when the matrix has a billion rows?

**You need:** 21.5, 13.8. **You get:** the power method on a sparse matrix.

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
```

```python
rng = np.random.default_rng(15)
n = 200
links = []
for j in range(n):
    drawn = (n * rng.random(4) ** 2).astype(int)
    links.append([i for i in dict.fromkeys(drawn.tolist()) if i != j])
rank = np.full(n, 1.0 / n)
change = []
for k in range(60):
    following = np.full(n, 0.15 / n)
    for j in range(n):
        if not links[j]:
            following += 0.85 * rank[j] / n
            continue
        for i in links[j]:
            following[i] += 0.85 * rank[j] / len(links[j])
    change.append(np.abs(following - rank).sum())
    rank = following
steps = np.arange(1, 61)
plt.figure(figsize=(8, 4.5))
plt.semilogy(steps, change, color=BLUE, linewidth=2, label='change per step')
plt.semilogy(steps, 0.85 ** steps, '--', color=GRAY, label='0.85^k')
plt.xlabel('step'); plt.legend(loc='upper right')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

$$r \leftarrow \alpha Lr + \frac{1-\alpha}{n}\mathbf 1 \tag{1}$$

One never forms the full matrix: each page sends its rank along its links. The error falls at least as $\alpha^k$, whatever $n$.

## Compute

```python
print(f'sum of ranks {num(rank.sum(), 6)}, best page {int(np.argmax(rank))}, its rank {num(rank.max())}')
print(f'average rank {num(1.0 / n, 6)}')
```

```text
sum of ranks 1, best page 0, its rank 0.0509
average rank 0.005
```

## Check

```python
check(abs(rank.sum() - 1) < 1e-9, 'a probability')
check(change[-1] < 0.85 ** 60 * 2, 'fast convergence')
print('sixty sparse multiplications')
```

```text
sixty sparse multiplications
```

### Answer

By repeating (1), whose cost is the number of links.

## Limits

The damping $\alpha$ is a choice; near 1 the convergence slows and the ranking becomes sensitive.

## Exercises

1. What are pages with no links out?
2. Why the random jump?

### Solutions

1. They would lose rank: spread it over all.
2. To make the steady state unique and reachable.

## Summary

- A huge eigenvector problem solved by multiplication only.
