# 10.4 A = QR

**Question.** What matrix connects the vectors of 10.3 before and after?

**You need:** 10.3, 5.6. **You get:** the second great factorisation.

## The picture

```ndsharp
double[,] A = Matrix([1, 1, 0], [1, 0, 1], [0, 1, 1]);
var Q = Orth(A);
var R = Multiply(Transpose(Q), A);
double[][] Cells(double[,] M) => Enumerable.Range(0, 3).Select(i => Row(M, i)).ToArray();
NewFigure(12, 3.8);
foreach (var (k, M, title) in new[] { (1, A, "A"), (2, Q, "Q: orthonormal"), (3, R, "R: triangular") })
{
    Subplot(1, 3, k); Image(Cells(M), 0, 3, 0, 3, topFirst: true, min: -2, max: 2);
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) Text(j + 0.2, 2.45 - i, Abs(M[i, j]) < 1e-12 ? "0" : M[i, j].ToString("0.##"));
    Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The $k$-th input uses only the first $k$ of the $q$'s:

$$A = QR, \qquad R = Q^\mathsf{T}A \ \text{upper triangular} \tag{1}$$

with $r_{ij} = q_i \cdot a_j$. Then the normal equations become easy:

$$R\hat x = Q^\mathsf{T}b \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("Q =\n" + Show(Q, "0.####") + "\nR =\n" + Show(Matrix(Row(R, 0).Map(Clean), Row(R, 1).Map(Clean), Row(R, 2).Map(Clean)), "0.####"));
double Clean(double v) => Abs(v) < 1e-12 ? 0 : v;
```

```text
Q =
[ 0.7071   0.4082  -0.5774 ]
[ 0.7071  -0.4082   0.5774 ]
[      0   0.8165   0.5774 ]
R =
[ 1.4142  0.7071  0.7071 ]
[      0  1.2247  0.4082 ]
[      0       0  1.1547 ]
```

## Check

```ndsharp
var QR = Multiply(Q, R);
Check(QR.Cast<double>().Zip(A.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "Q R = A");
Check(Abs(R[1, 0]) < 1e-12 && Abs(R[2, 0]) < 1e-12 && Abs(R[2, 1]) < 1e-12, "triangular");
Console.WriteLine($"r11 = {R[0, 0]:0.####}, r22 = {R[1, 1]:0.####}, r33 = {R[2, 2]:0.####}");
```

```text
r11 = 1.4142, r22 = 1.2247, r33 = 1.1547
```

### Answer

The upper triangular $R = Q^\mathsf{T}A$: $A = QR$.

## Limits

Some libraries return $R$ with negative diagonal entries and the matching columns of $Q$ reversed: both are valid.

## Exercises

1. What is $\lvert\det A\rvert$ in terms of $R$?
2. Why does (2) follow?

### Solutions

1. The product of the absolute diagonal entries.
2. $A^\mathsf{T}A = R^\mathsf{T}R$.

## Summary

- Gram-Schmidt is the factorisation $A = QR$.
