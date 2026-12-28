# 13.7 Repeated eigenvalues

**Question.** $2I$ and $\begin{bmatrix}2&1\\0&2\end{bmatrix}$ have the same eigenvalues. Do they have the same eigenvectors?

**You need:** 13.2, 6.6. **You get:** algebraic and geometric multiplicity.

## The picture

```ndsharp
double[,] A = Matrix([2, 0], [0, 2]), B = Matrix([2, 1], [0, 2]);
NewFigure(10, 5);
foreach (var (k, M) in new[] { (1, A), (2, B) })
{
    Subplot(1, 2, k);
    foreach (var t in Linspace(0, 2 * PI, 17)[..16])
    {
        double[] v = [Cos(t), Sin(t)];
        var w = Multiply(M, v);
        Plot([v[0], w[0]], [v[1], w[1]], Blue, 1);
    }
    Circle(); AxisEqual(); XLim(-3, 3); YLim(-3, 3); Title(k == 1 ? "all directions kept" : "one direction kept");
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **algebraic** multiplicity of $\lambda$ is how often it is a root; the **geometric** multiplicity is $\dim N(A - \lambda I)$:

$$1 \le \text{geometric} \le \text{algebraic} \tag{1}$$

When they differ, there are not enough eigenvectors: the matrix is **defective**.

## Compute

```ndsharp
foreach (var M in new[] { A, B })
{
    var N = NullSpace(Subtract(M, Scale(2, Identity(2))));
    Console.WriteLine($"geometric multiplicity {N.GetLength(1)}");
}
```

```text
geometric multiplicity 2
geometric multiplicity 1
```

## Check

```ndsharp
Check(CharPoly(A).SequenceEqual(CharPoly(B)), "same polynomial");
Check(NullSpace(Subtract(A, Scale(2, Identity(2)))).GetLength(1) == 2 && NullSpace(Subtract(B, Scale(2, Identity(2)))).GetLength(1) == 1, "2 and 1");
Console.WriteLine("same eigenvalues, different eigenvectors");
```

```text
same eigenvalues, different eigenvectors
```

### Answer

No. $2I$ keeps every direction; the other keeps only the $x$ axis.

## Limits

In floating point a repeated root splits into two close ones: deciding "repeated" needs a tolerance.

## Exercises

1. Is every matrix with distinct eigenvalues non-defective?
2. Geometric multiplicity of 0 for the zero matrix of size 3?

### Solutions

1. Yes.
2. 3.

## Summary

- Repeated roots may or may not bring enough eigenvectors.
