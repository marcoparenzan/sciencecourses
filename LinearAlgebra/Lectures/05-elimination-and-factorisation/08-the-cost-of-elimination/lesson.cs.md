# 5.8 The cost of elimination

**Question.** A 1000×1000 system takes one second. How long for 10000×10000?

**You need:** 5.3. **You get:** how the work grows with size.

## The picture

Each pivot updates a square that gets smaller: the work fills a pyramid.

```ndsharp
NewFigure();
int size = 8;
for (int k = 0; k < size - 1; k++)
{
    double side = size - 1 - k, o = k * 0.5;
    Polygon([o, o + side, o + side, o], [o, o, o + side, o + side], Blue, 0.2);
}
AxisEqual(); Title("the squares updated by the successive pivots");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

At step $k$ a square of side $n - k$ is updated:

$$\sum_{k=1}^{n}(n-k)^2 \approx \frac{n^3}{3} \tag{1}$$

The volume of a pyramid. Ten times the size costs a thousand times the work.

## Compute

```ndsharp
long Count(int n)
{
    long work = 0;
    for (int k = 0; k < n; k++)
        for (int i = k + 1; i < n; i++)
            for (int j = k + 1; j < n; j++) work++;
    return work;
}
foreach (var n in new[] { 10, 100, 1000 })
    Console.WriteLine($"n = {n,5}: {Count(n),10}   n^3/3 = {Pow(n, 3) / 3:0}");
```

```text
n =    10:        285   n^3/3 = 333
n =   100:     328350   n^3/3 = 333333
n =  1000:  332833500   n^3/3 = 333333333
```

## Check

```ndsharp
double ratio = (double)Count(1000) / Count(100);
Console.WriteLine($"ratio 1000 / 100: {ratio:0}");
Check(Count(10) == 285 && ratio > 990 && ratio < 1050, "cubic growth");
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
