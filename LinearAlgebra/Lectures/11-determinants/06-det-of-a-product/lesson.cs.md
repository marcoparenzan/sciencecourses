# 11.6 det(AB) = det A · det B

**Question.** $A$ enlarges areas 5 times, $B$ twice. What does $AB$ do, and $A^{-1}$?

**You need:** 3.1, 11.1. **You get:** the multiplication rule.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 3]), B = Matrix([1, 1], [0, 2]);
double[] sx = [0, 1, 1, 0], sy = [0, 0, 1, 1];
NewFigure(12, 4);
foreach (var (k, M, title) in new[] { (1, Identity(2), "area 1"), (2, B, "after B: area 2"), (3, Multiply(A, B), "then A: area 10") })
{
    Subplot(1, 3, k);
    Polygon(sx.Map(sy, (a, b) => M[0, 0] * a + M[0, 1] * b), sx.Map(sy, (a, b) => M[1, 0] * a + M[1, 1] * b), Blue, 0.5);
    Grid(); AxisEqual(); XLim(-1, 8); YLim(-1, 8); Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

One movement after another multiplies the area factors:

$$\det(AB) = \det A\,\det B \tag{1}$$

Hence $\det A^{-1} = 1/\det A$, $\det A^k = (\det A)^k$. Also $\det A^\mathsf{T} = \det A$.

## Compute

```ndsharp
Console.WriteLine($"det A = {Det(A):0.##}, det B = {Det(B):0.##}, det AB = {Det(Multiply(A, B)):0.##}");
Console.WriteLine($"det A^-1 = {Det(Inverse(A)):0.##}, det A^T = {Det(Transpose(A)):0.##}");
```

```text
det A = 5, det B = 2, det AB = 10
det A^-1 = 0.2, det A^T = 5
```

## Check

```ndsharp
Seed(12);
for (int k = 0; k < 100; k++)
{
    var M = Matrix(Randn(3), Randn(3), Randn(3)); var N = Matrix(Randn(3), Randn(3), Randn(3));
    Check(Abs(Det(Multiply(M, N)) - Det(M) * Det(N)) < 1e-8 * (1 + Abs(Det(M) * Det(N))), "product rule");
}
Check(Abs(Det(Multiply(A, B)) - 10) < 1e-12 && Abs(Det(Inverse(A)) - 0.2) < 1e-12, "10 and 0.2");
```

### Answer

$AB$ enlarges 10 times; $A^{-1}$ shrinks to $1/5$.

## Limits

There is no such rule for sums.

## Exercises

1. What are the possible determinants of an orthogonal matrix?
2. Of a matrix with $P^2 = P$?

### Solutions

1. $\pm1$.
2. 0 or 1.

## Summary

- Determinants multiply.
- Similar matrices have the same one.
