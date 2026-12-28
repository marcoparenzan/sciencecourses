# 20.7 The QR algorithm for eigenvalues

**Question.** How are all the eigenvalues of a matrix actually computed?

**You need:** 10.4, 14.7. **You get:** the workhorse behind `Eig`.

## The picture

The entries below the diagonal shrink step by step.

```ndsharp
(double[,] Q, double[,] R) Qr(double[,] M)
{
    int n = M.GetLength(0);
    var q = new double[n, n]; var r = new double[n, n];
    for (int j = 0; j < n; j++)
    {
        var v = Column(M, j);
        for (int i = 0; i < j; i++) { r[i, j] = Dot(Column(q, i), v); v = v.Map(Column(q, i), (a, b) => a - r[i, j] * b); }
        r[j, j] = Norm(v);
        for (int i = 0; i < n; i++) q[i, j] = v[i] / r[j, j];
    }
    return (q, r);
}
double[,] A = Matrix([4, 1, 1], [1, 3, 1], [1, 1, 1]);
var T = A;
var below = new List<double>();
for (int k = 0; k < 30; k++)
{
    var (Q, R) = Qr(T);
    T = Multiply(R, Q);
    below.Add(Max(Abs(T[1, 0]), Max(Abs(T[2, 0]), Abs(T[2, 1]))));
}
NewFigure(8, 4.5);
Semilogy(Arange(1, 31), below.ToArray(), Blue, style: "o-", label: "largest entry below the diagonal");
XLabel("step"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A_k = Q_kR_k, \qquad A_{k+1} = R_kQ_k = Q_k^\mathsf{T}A_kQ_k \tag{1}$$

Every $A_k$ is similar to $A$, and they tend to triangular (Schur) form. Real codes add shifts and first reduce to nearly triangular shape.

## Compute

```ndsharp
var diagonal = Arange(3).Map(i => T[(int)i, (int)i]);
Console.WriteLine($"diagonal after 30 steps {Show(diagonal, "0.######")}");
Console.WriteLine($"Eig                     {Cx(Eig(A).Values, "0.######")}");
```

```text
diagonal after 30 steps [5.08613 2.428007 0.485863]
Eig                     [5.08613  2.428007  0.485863]
```

## Check

```ndsharp
Check(diagonal.Map(Eig(A).Values, (d, z) => Abs(d - z.Real)).Max() < 1e-6, "eigenvalues on the diagonal");
Check(below[^1] < 1e-6, "triangular");
Console.WriteLine("similarity steps reveal the spectrum");
```

```text
similarity steps reveal the spectrum
```

### Answer

By factoring $A = QR$, multiplying back as $RQ$, and repeating.

## Limits

Without shifts, convergence is slow when two eigenvalues have nearly the same size.

## Exercises

1. Why does (1) keep the eigenvalues?
2. Why no finite algorithm in general?

### Solutions

1. It is a similarity.
2. It would solve polynomials of degree 5 and more by formulae.

## Summary

- Eigenvalues are found by iteration, never by the polynomial.
