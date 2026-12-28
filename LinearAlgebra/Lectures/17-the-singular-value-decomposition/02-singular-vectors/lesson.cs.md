# 17.2 Singular values and singular vectors

**Question.** Which perpendicular pair stays perpendicular under $A$?

**You need:** 17.1. **You get:** $Av_k = \sigma_k u_k$.

## The picture

```ndsharp
double[,] A = Matrix([3, 0], [4, 5]);
var (U, S, Vt) = Svd(A);
var V = Transpose(Vt);
NewFigure(10, 5);
Subplot(1, 2, 1); Circle(); Arrow(Column(V, 0), Blue, "v1"); Arrow(Column(V, 1), Orange, "v2"); AxisEqual(); XLim(-1.5, 1.5); YLim(-1.5, 1.5); Legend("lower left"); Title("in");
Subplot(1, 2, 2); Arrow(Multiply(A, Column(V, 0)), Blue, "A v1"); Arrow(Multiply(A, Column(V, 1)), Orange, "A v2"); AxisEqual(); XLim(-7, 7); YLim(-1, 7); Legend("lower left"); Title("out");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

There are orthonormal $v_1, \dots$ (inputs) and $u_1, \dots$ (outputs) with

$$A v_k = \sigma_k u_k \tag{1}$$

The $v_k$ are eigenvectors of $A^\mathsf{T}A$, the $u_k = Av_k/\sigma_k$ of $AA^\mathsf{T}$.

## Compute

```ndsharp
Console.WriteLine("V =\n" + Show(V, "0.####"));
Console.WriteLine("U =\n" + Show(U, "0.####"));
```

```text
V =
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
U =
[ 0.3162   0.9487 ]
[ 0.9487  -0.3162 ]
```

## Check

```ndsharp
for (int k = 0; k < 2; k++)
    Check(Norm(Multiply(A, Column(V, k)).Map(Column(U, k), (a, b) => a - S[k] * b)) < 1e-9, "A v = s u");
Check(Abs(Dot(Column(U, 0), Column(U, 1))) < 1e-9 && Abs(Dot(Column(V, 0), Column(V, 1))) < 1e-9, "both pairs perpendicular");
Check(Abs(Abs(V[0, 0]) - Sqrt(0.5)) < 1e-9, "(1,1)");
Console.WriteLine("singular vectors");
```

```text
singular vectors
```

### Answer

$v_1 = (1,1)/\sqrt2$ and $v_2 = (1,-1)/\sqrt2$, up to sign.

## Limits

When $\sigma_1 = \sigma_2$ any perpendicular pair serves.

## Exercises

1. $A^\mathsf{T}u_k$?
2. Signs of $u_k$ and $v_k$?

### Solutions

1. $\sigma_k v_k$.
2. They can be flipped together.

## Summary

- Two orthonormal bases in which the matrix only stretches.
