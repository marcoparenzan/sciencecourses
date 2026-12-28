# 14.2 Powers of a matrix

**Question.** What is $\begin{bmatrix}4&1\\2&3\end{bmatrix}^{10}$, without nine multiplications?

**You need:** 14.1. **You get:** powers through eigenvalues.

## The picture

```ndsharp
double[,] A = Matrix([4, 1], [2, 3]);
var k = Arange(1, 11);
NewFigure(7, 4.5);
Semilogy(k, k.Map(m => Power(A, (int)m)[0, 0]), Blue, 2, label: "entry of A^k");
Semilogy(k, k.Map(m => Pow(5, m)), Gray, style: "--", label: "5^k");
XLabel("k"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The inner factors cancel:

$$A^k = S\Lambda^k S^{-1} \tag{1}$$

Only the eigenvalues are raised to the power. The largest soon dominates.

## Compute

```ndsharp
double[,] S = Matrix([1, -1], [1, 2]);
var L = Matrix([Pow(5, 10), 0], [0, Pow(2, 10)]);
var viaEigen = Multiply(Multiply(S, L), Inverse(S));
Console.WriteLine("S L^10 S^-1 =\n" + Show(viaEigen, "0"));
Console.WriteLine("A^10 =\n" + Show(Power(A, 10), "0"));
```

```text
S L^10 S^-1 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
A^10 =
[ 6510758  3254867 ]
[ 6509734  3255891 ]
```

## Check

```ndsharp
Check(Subtract(viaEigen, Power(A, 10)).Cast<double>().All(v => Abs(v) < 1e-6), "same matrix");
Check(Power(A, 10)[0, 0] == 6510758, "first entry");
Console.WriteLine("powers from eigenvalues");
```

```text
powers from eigenvalues
```

### Answer

The entry top left is 6510758; the whole matrix is $S\,\mathrm{diag}(5^{10}, 2^{10})\,S^{-1}$.

## Limits

For exact integers, repeated squaring is safer than floating eigenvalues.

## Exercises

1. $A^{-1}$ from (1)?
2. A square root of $A$?

### Solutions

1. $S\Lambda^{-1}S^{-1}$.
2. $S\sqrt{\Lambda}S^{-1}$.

## Summary

- Powers, inverses and roots act on the eigenvalues.
