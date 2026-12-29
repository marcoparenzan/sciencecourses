# 5.8 The cost of elimination

**Question.** A 1000×1000 system takes one second. How long for 10000×10000?

**You need:** 5.3. **You get:** how the work grows with size.

## The picture

Each pivot updates a square that gets smaller: the work fills a pyramid.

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
plt.figure()
size = 8
for k in range(size - 1):
    side, o = size - 1 - k, k * 0.5
    plt.fill([o, o + side, o + side, o], [o, o, o + side, o + side], color=BLUE, alpha=0.2)
plt.axis('equal'); plt.title('the squares updated by the successive pivots')
plt.show()
```

![Figure 1](lesson.py_images/cell-003-1.png)

## Equations

At step $k$ a square of side $n - k$ is updated:

$$\sum_{k=1}^{n}(n-k)^2 \approx \frac{n^3}{3} \tag{1}$$

The volume of a pyramid. Ten times the size costs a thousand times the work.

## Compute

```python
def count(n):
    work = 0
    for k in range(n):
        work += (n - k - 1) ** 2          # one for every pair i, j below and right of the pivot
    return work

for n in (10, 100, 1000):
    print(f'n = {n:5d}: {count(n):10d}   n^3/3 = {n**3 / 3:.0f}')
```

```text
n =    10:        285   n^3/3 = 333
n =   100:     328350   n^3/3 = 333333
n =  1000:  332833500   n^3/3 = 333333333
```

## Check

```python
ratio = count(1000) / count(100)
print(f'ratio 1000 / 100: {ratio:.0f}')
check(count(10) == 285 and 990 < ratio < 1050, 'cubic growth')
```

```text
ratio 1000 / 100: 1014
```

### Answer

About 1000 seconds, a quarter of an hour.

## Limits

Operation counts are not running times: memory traffic matters, and large matrices stop fitting in the cache. A 10000×10000 array of doubles needs 800 MB.

## Exercises

1. And for 2000×2000?
2. What does back substitution cost?

### Solutions

1. About 8 seconds.
2. About $n^2/2$: negligible beside the elimination.

## Summary

- Elimination is $O(n^3)$, substitution $O(n^2)$.
- Structure in the matrix is the way to do better (5.9).
