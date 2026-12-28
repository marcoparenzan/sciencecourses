# 11.4 Computing by elimination

**Question.** What is the determinant of the matrix of 5.2?

**You need:** 11.3, 5.6. **You get:** the practical way.

## The picture

Elimination is a sequence of shears; they keep volumes:

```ndsharp
double[,] A = Matrix([1, 2, 1], [3, 8, 1], [0, 4, 1]);
double[,] U = Matrix([1, 2, 1], [0, 2, -2], [0, 0, 5]);
void Box(double[,] M)
{
    double[] o = [0, 0, 0];
    double[] C(int i) => o.Map(Column(M, 0), (x, y) => x + (i & 1) * y).Map(Column(M, 1), (x, y) => x + ((i >> 1) & 1) * y).Map(Column(M, 2), (x, y) => x + ((i >> 2) & 1) * y);
    for (int i = 0; i < 8; i++) for (int bit = 1; bit < 8; bit *= 2) if ((i & bit) == 0) { var p = C(i); var q = C(i | bit); Plot3([p[0], q[0]], [p[1], q[1]], [p[2], q[2]], Blue, 1.5); }
}
NewFigure(12, 5);
Subplot(1, 2, 1); Space(10, 18, -55); Box(A); Title("box on the columns of A");
Subplot(1, 2, 2); Space(10, 18, -55); Box(U); Title("box on the columns of U");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $PA = LU$ and $\det L = 1$:

$$\det A = \pm \prod_i u_{ii} \tag{1}$$

the sign given by the number of row exchanges. A triangular matrix has the product of its diagonal as determinant.

## Compute

```ndsharp
Console.WriteLine($"pivots: {U[0, 0]}, {U[1, 1]}, {U[2, 2]}, product {U[0, 0] * U[1, 1] * U[2, 2]}");
Console.WriteLine($"Det(A) = {Det(A):0.####}");
```

```text
pivots: 1, 2, 5, product 10
Det(A) = 10
```

## Check

```ndsharp
double[] c0 = Column(A, 0), c1 = Column(A, 1), c2 = Column(A, 2);
double[] cross = [c1[1] * c2[2] - c1[2] * c2[1], c1[2] * c2[0] - c1[0] * c2[2], c1[0] * c2[1] - c1[1] * c2[0]];
Console.WriteLine($"triple product: {Dot(c0, cross)}");
Check(Dot(c0, cross) == 10 && Abs(Det(A) - 10) < 1e-12, "10");
```

```text
triple product: 10
```

### Answer

10, the product of the pivots.

## Limits

The determinant over- or underflows easily for large matrices; use the sum of the logarithms of the pivots. It is not a test of near singularity (4.8).

## Exercises

1. What if a pivot is zero and no exchange helps?
2. $\det$ after exchanging two rows of $A$?

### Solutions

1. $\det A = 0$.
2. $-10$.

## Summary

- Eliminate, multiply the pivots, mind the sign.
