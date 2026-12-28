# 13.8 The power method

**Question.** How can we find the largest eigenvalue using only multiplications?

**You need:** 13.1. **You get:** the simplest eigenvalue algorithm.

## The picture

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
double[] x = [1, 0];
NewFigure(6, 6);
Circle();
var estimates = new List<double>();
for (int k = 0; k < 8; k++)
{
    Arrow(x, Blue);
    var y = Multiply(A, x);
    estimates.Add(Dot(x, y));
    x = y.Map(v => v / Norm(y));
}
Arrow(x, Black, "after 8 steps");
AxisEqual(); XLim(-0.2, 1.4); YLim(-0.2, 1.4); Legend("lower right"); Title("the arrow leans to (1,1)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Write $x = \sum c_k v_k$ in eigenvectors. Then

$$A^m x = \sum_k c_k \lambda_k^m v_k = \lambda_1^m\Big(c_1 v_1 + \sum_{k>1} c_k (\lambda_k/\lambda_1)^m v_k\Big) \tag{1}$$

If $|\lambda_1| > |\lambda_k|$ and $c_1 \ne 0$, the direction tends to $v_1$. The error shrinks by $|\lambda_2/\lambda_1|$ per step.

## Compute

```ndsharp
Console.WriteLine($"estimates {Show(estimates, "0.######")}");
```

```text
estimates [2 2.8 2.97561 2.99726 2.999695 2.999966 2.999996 3]
```

## Check

```ndsharp
Check(Abs(estimates[^1] - 3) < 1e-6, "tends to 3");
Check(Abs(x[0] - x[1]) < 1e-3, "tends to (1,1)");
Console.WriteLine("largest eigenvalue 3");
```

```text
largest eigenvalue 3
```

### Answer

Apply the matrix again and again, rescaling each time: the arrow turns towards the dominant eigenvector, and $x^\mathsf{T}Ax$ tends to $\lambda_1$.

## Limits

It fails when two eigenvalues share the largest modulus, for instance a complex pair.

## Exercises

1. How to get the smallest eigenvalue?
2. Starting exactly at $(1,-1)$, what happens?

### Solutions

1. Iterate with $A^{-1}$, solving a system each step.
2. It stays there: $c_1 = 0$.

## Summary

- Repeated application picks out the dominant direction.
