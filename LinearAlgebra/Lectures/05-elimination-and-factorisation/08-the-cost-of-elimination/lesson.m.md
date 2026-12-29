# 5.8 The cost of elimination

**Question.** A 1000×1000 system takes one second. How long for 10000×10000?

**You need:** 5.3. **You get:** how the work grows with size.

## The picture

Each pivot updates a square that gets smaller: the work fills a pyramid.

```matlab
% Helpers of this lesson
function check(condition, what)
  if ~condition, error('check failed: %s', what); end
end
```

```matlab
figure
count_of_pivots = 8;
for k = 0:count_of_pivots-2
  side = count_of_pivots - 1 - k; o = k * 0.5;
  fill([o o+side o+side o], [o o o+side o+side], '#2a78d6', 'FaceAlpha', 0.2), hold on
end
axis equal, title('the squares updated by the successive pivots')
```

![Figure 1](lesson.m_images/cell-003-1.png)

## Equations

At step $k$ a square of side $n - k$ is updated:

$$\sum_{k=1}^{n}(n-k)^2 \approx \frac{n^3}{3} \tag{1}$$

The volume of a pyramid. Ten times the size costs a thousand times the work.

## Compute

```matlab
function work = count_work(n)
  work = 0;
  for k = 0:n-1
    work = work + (n - k - 1)^2;          % one for every pair i, j below and right of the pivot
  end
end

for n = [10 100 1000]
  fprintf('n = %5d: %10d   n^3/3 = %.0f\n', n, count_work(n), n^3 / 3)
end
```

```text
n =    10:        285   n^3/3 = 333
n =   100:     328350   n^3/3 = 333333
n =  1000:  332833500   n^3/3 = 333333333
```

## Check

```matlab
ratio = count_work(1000) / count_work(100);
fprintf('ratio 1000 / 100: %.0f\n', ratio)
check(count_work(10) == 285 && ratio > 990 && ratio < 1050, 'cubic growth')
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
