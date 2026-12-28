# 7.5 Rank

**Question.** A 3×5 matrix: how many independent columns can it have at most? And independent rows?

**You need:** 7.3. **You get:** the most important number of a matrix.

## The picture

The image of the unit circle shows the rank of a 2×2 matrix:

```ndsharp
double[] t = Linspace(0, 2 * PI, 200);
NewFigure(12, 4);
foreach (var (k, M, title) in new[] { (1, Matrix([2, 1], [1, 2]), "rank 2: ellipse"), (2, Matrix([1, 2], [0.5, 1]), "rank 1: segment"), (3, Matrix([0, 0], [0, 0]), "rank 0: point") })
{
    Subplot(1, 3, k);
    var p = t.Map(s => Multiply(M, [Cos(s), Sin(s)]));
    Plot(p.Map(v => v[0]), p.Map(v => v[1]), Blue, 2);
    if (k == 3) Plot([0], [0], Blue, style: "o");
    Grid(); AxisEqual(); XLim(-3, 3); YLim(-3, 3); Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **rank** $r$ is the number of pivots. It equals the dimension of the column space **and** of the row space:

$$r = \dim C(A) = \dim C(A^\mathsf{T}) \le \min(m, n) \tag{1}$$

For products: $\operatorname{rank}(AB) \le \min(\operatorname{rank}A, \operatorname{rank}B)$.

## Compute

```ndsharp
double[,] M = Matrix([1, 0, 0, 1, 2], [0, 1, 0, 3, 1], [0, 0, 1, 1, 1]);
Console.WriteLine($"rank of M: {MatrixRank(M)}, of its transpose: {MatrixRank(Transpose(M))}");
Seed(9);
for (int k = 0; k < 4; k++)
{
    var R = new double[3, 5];
    for (int i = 0; i < 3; i++) for (int j = 0; j < 5; j++) R[i, j] = Randn();
    Console.WriteLine($"random 3x5: rank {MatrixRank(R)}");
}
```

```text
rank of M: 3, of its transpose: 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
random 3x5: rank 3
```

## Check

```ndsharp
Check(MatrixRank(M) == 3 && MatrixRank(Transpose(M)) == 3, "row rank = column rank");
var P = Matrix([1, 0], [0, 0]); var Q = Matrix([0, 0], [0, 1]);
Console.WriteLine($"rank P {MatrixRank(P)}, rank Q {MatrixRank(Q)}, rank PQ {MatrixRank(Multiply(P, Q))}");
Check(MatrixRank(Multiply(P, Q)) == 0, "the rank of a product can drop");
```

```text
rank P 1, rank Q 1, rank PQ 0
```

### Answer

Three of each: rows and columns always have the same number.

## Limits

A random matrix has full rank; data that should be of low rank look full because of noise (17.5).

## Exercises

1. What is the rank of $uv^\mathsf{T}$ with $u, v \ne 0$?
2. When is a square matrix invertible?

### Solutions

1. 1.
2. When the rank equals $n$.

## Summary

- Rank: pivots, independent columns, independent rows.
- Multiplying cannot raise it.
