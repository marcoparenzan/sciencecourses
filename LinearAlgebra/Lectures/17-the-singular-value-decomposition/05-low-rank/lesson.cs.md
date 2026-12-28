# 17.5 Best approximation of low rank

**Question.** Which rank-1 matrix is closest to $\begin{bmatrix}3&0\\4&5\end{bmatrix}$?

**You need:** 17.3. **You get:** the Eckart-Young theorem.

## The picture

```ndsharp
double[,] A = Matrix([3, 0], [4, 5]);
var (U, S, Vt) = Svd(A);
var A1 = Scale(S[0], Outer(Column(U, 0), Row(Vt, 0)));
var t = Linspace(0, 2 * PI, 200);
NewFigure(6, 6);
foreach (var (M, color, label) in new[] { (A, Black, "A: an ellipse"), (A1, Blue, "A1: a segment") })
{
    var image = t.Map(a => Multiply(M, new[] { Cos(a), Sin(a) }));
    Plot(image.Map(p => p[0]), image.Map(p => p[1]), color, 2, label: label);
}
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Keep the $k$ largest terms, $A_k = \sum_{i\le k}\sigma_i u_i v_i^\mathsf{T}$. No matrix of rank $k$ is closer:

$$\|A - A_k\|_2 = \sigma_{k+1}, \qquad \|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \cdots} \tag{1}$$

## Compute

```ndsharp
var E = Subtract(A, A1);
double Frobenius(double[,] M) => Sqrt(M.Cast<double>().Sum(v => v * v));
Console.WriteLine("A1 =\n" + Show(A1));
Console.WriteLine($"error {Frobenius(E):0.####}");
```

```text
A1 =
[ 1.5  1.5 ]
[ 4.5  4.5 ]
error 2.2361
```

## Check

```ndsharp
Check(Subtract(A1, Matrix([1.5, 1.5], [4.5, 4.5])).Cast<double>().All(v => Abs(v) < 1e-9), "A1");
Check(Abs(Frobenius(E) - Sqrt(5)) < 1e-9, "error is sigma 2");
Seed(5);
for (int i = 0; i < 2000; i++)
    Check(Frobenius(Subtract(A, Outer(Randn(2).Map(v => 4 * v), Randn(2)))) >= Frobenius(E) - 1e-9, "no random rank-1 does better");
Console.WriteLine("best rank 1");
```

```text
best rank 1
```

### Answer

$\begin{bmatrix}1.5&1.5\\4.5&4.5\end{bmatrix}$, at distance $\sqrt5$.

## Limits

"Closest" refers to these norms. If $\sigma_k = \sigma_{k+1}$ the best $A_k$ is not unique.

## Exercises

1. Best rank-0 approximation and its error?
2. Error of $A_2$ here?

### Solutions

1. 0, with error $\sqrt{\sigma_1^2+\sigma_2^2}$.
2. 0.

## Summary

- Truncating the SVD is the best compression by rank.
