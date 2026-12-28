# 11.2 Sign and orientation

**Question.** What does a negative determinant mean?

**You need:** 11.1, 2.3. **You get:** orientation.

## The picture

```ndsharp
double[] fx = [0, 1, 1, 0.4, 0.4, 0], fy = [0, 0, 0.4, 0.4, 2, 2];
NewFigure(9, 4.5);
foreach (var (k, M) in new[] { (1, Matrix([3, 1], [1, 2])), (2, Matrix([1, 3], [2, 1])) })
{
    Subplot(1, 2, k);
    Polygon(fx.Map(fy, (a, b) => M[0, 0] * a + M[0, 1] * b), fx.Map(fy, (a, b) => M[1, 0] * a + M[1, 1] * b), Gray, 0.5);
    Arrow(Column(M, 0), Blue); Arrow(Column(M, 1), Orange);
    AxisEqual(); Grid(); XLim(-1, 7); YLim(-1, 6); Title($"det = {Det(M):0}");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

In the first, going from blue to orange is counterclockwise, as for $e_1, e_2$. In the second it is clockwise: the letter is mirrored.

## Equations

$$\det[a\;b] = -\det[b\;a] \tag{1}$$

Positive: orientation kept. Negative: reversed. Zero: flattened.

## Compute

```ndsharp
Console.WriteLine($"det [a b] = {Det(Matrix([3, 1], [1, 2])):0}, det [b a] = {Det(Matrix([1, 3], [2, 1])):0}");
foreach (var (name, M) in new[] { ("rotation", Matrix([0, -1], [1, 0])), ("mirror", Matrix([1, 0], [0, -1])), ("projection", Matrix([1, 0], [0, 0])) })
    Console.WriteLine($"{name}: {Det(M):0}");
```

```text
det [a b] = 5, det [b a] = -5
rotation: 1
mirror: -1
projection: 0
```

## Check

```ndsharp
Check(Abs(Det(Matrix([3, 1], [1, 2])) - 5) < 1e-12 && Abs(Det(Matrix([1, 3], [2, 1])) + 5) < 1e-12, "sign flips with the order");
Console.WriteLine("swapping the columns changes the sign");
```

```text
swapping the columns changes the sign
```

### Answer

The movement reverses orientation: it contains a mirror.

## Limits

In space the sign says whether a right-handed frame stays right-handed.

## Exercises

1. What is the determinant of the mirror $-I$ in space?
2. And of $-I$ in the plane?

### Solutions

1. $-1$.
2. $+1$: a half turn.

## Summary

- The sign of $\det$ is orientation.
