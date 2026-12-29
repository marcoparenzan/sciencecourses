# 26.14 Ranking pages and networks

**Question.** Four pages link to each other. Which is the most important?

**You need:** 13.1, 13.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Rank pages | link matrix | dominant eigenvector (13.8) |
| Communities in a network | graph Laplacian | second eigenvector (16.2) |
| Number of paths of length k | adjacency matrix | power (14.2) |
| Flows and bottlenecks | incidence matrix | four subspaces (7.6) |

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
# column j: where a reader on page j goes. 1 -> 2,3,4; 2 -> 3,4; 3 -> 1; 4 -> 1,3
L = np.array([[0, 0, 1, 0.5], [1.0 / 3, 0, 0, 0], [1.0 / 3, 0.5, 0, 0.5], [1.0 / 3, 0.5, 0, 0]])
G = 0.85 * L + 0.15 / 4
rank = np.array([0.25, 0.25, 0.25, 0.25])
for k in range(60):
    rank = G @ rank
plt.figure(figsize=(7, 4))
plt.bar([1, 2, 3, 4], rank, color=BLUE)
plt.xlabel('page'); plt.ylim(0, 0.45)
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

A reader follows a link with probability 0.85, otherwise jumps anywhere. The share of time on each page is the vector with

$$G r = r \tag{1}$$

an eigenvector with eigenvalue 1, found by repeated multiplication.

## Compute

```python
print(f'ranks {show(rank, 4)}')
```

```text
ranks [0.3682 0.1418 0.288 0.2021]
```

## Check

```python
check(np.linalg.norm(G @ rank - rank) < 1e-9, 'G r = r')
check(abs(rank.sum() - 1) < 1e-9 and int(np.argmax(rank)) == 0, 'page 1 wins')
print('page 1 first')
```

```text
page 1 first
```

### Answer

Page 1, then page 3: page 3 receives more links, but page 1 gets all the readers of page 3.

## Limits

Real search engines combine many more signals than links.
