# 14.8 Cayley-Hamilton

**Question.** Can $A^{-1}$ be written with $A$ and $I$ only?

**You need:** 13.2, 14.2. **You get:** a matrix satisfies its own polynomial.

## The picture

For a $2\times2$ matrix, $I$, $A$ and $A^2$ lie in one plane of the space of matrices: they are dependent.

```ndsharp
double[,] A = Matrix([4, 1], [2, 3]);
var k = Arange(0, 6);
NewFigure(7, 4);
Semilogy(k, k.Map(m => Power(A, (int)m).Cast<double>().Sum()), Blue, style: "o-", label: "sum of the entries of A^k");
XLabel("k"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $p(\lambda) = \det(\lambda I - A)$,

$$p(A) = 0 \tag{1}$$

Here $A^2 - 7A + 10I = 0$. Multiply by $A^{-1}$:

$$A^{-1} = \frac{7I - A}{10} \tag{2}$$

## Compute

```ndsharp
var pA = Add(Subtract(Multiply(A, A), Scale(7, A)), Scale(10, Identity(2)));
Console.WriteLine("p(A) =\n" + Show(pA));
var inv = Scale(0.1, Subtract(Scale(7, Identity(2)), A));
Console.WriteLine("(7I - A)/10 =\n" + Show(inv));
```

```text
p(A) =
[ 0  0 ]
[ 0  0 ]
(7I - A)/10 =
[  0.3  -0.1 ]
[ -0.2   0.4 ]
```

## Check

```ndsharp
Check(pA.Cast<double>().All(v => Abs(v) < 1e-12), "p(A) = 0");
Check(Subtract(inv, Inverse(A)).Cast<double>().All(v => Abs(v) < 1e-12), "inverse");
Console.WriteLine("inverse from the polynomial");
```

```text
inverse from the polynomial
```

### Answer

Yes: $A^{-1} = (7I - A)/10$.

## Limits

It needs a non-zero determinant, and is no way to invert large matrices.

## Exercises

1. $A^2$ in terms of $A$ and $I$?
2. Is $p(\lambda)$ always the smallest polynomial that kills $A$?

### Solutions

1. $7A - 10I$.
2. No: $2I$ is killed by $\lambda - 2$.

## Summary

- $A^n$ and beyond are combinations of $I, \dots, A^{n-1}$.
