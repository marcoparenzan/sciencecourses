# 12.5 A complex number is a 2×2 matrix

**Question.** Which matrix is $2+i$, and what is its determinant?

**You need:** 12.3, 11.1. **You get:** complex arithmetic inside matrix arithmetic.

## The picture

The columns are where $1$ and $i$ go.

```ndsharp
double[,] M(Complex z) => Matrix([z.Real, -z.Imaginary], [z.Imaginary, z.Real]);
Complex a = new(2, 1);
NewFigure(6, 6);
TransformedGrid(M(a), 3);
Arrow(Column(M(a), 0), Blue, "1 goes to 2+i"); Arrow(Column(M(a), 1), Orange, "i goes to -1+2i");
AxisEqual(); XLim(-4, 4); YLim(-4, 4); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$M(a+bi) = \begin{bmatrix}a&-b\\b&a\end{bmatrix} = aI + bJ \tag{1}$$

Sum and product agree with those of numbers:

$$M(z+w) = M(z) + M(w), \qquad M(zw) = M(z)M(w) \tag{2}$$

Also $\det M(z) = |z|^2$ and $M(\bar z) = M(z)^\mathsf{T}$.

## Compute

```ndsharp
Complex b = new(1, -3);
Console.WriteLine("M(a) =\n" + Show(M(a)));
Console.WriteLine("M(a) M(b) =\n" + Show(Multiply(M(a), M(b))));
Console.WriteLine($"a b = {Cx(a * b)}, det M(a) = {Det(M(a)):0.####}");
```

```text
M(a) =
[ 2  -1 ]
[ 1   2 ]
M(a) M(b) =
[  5  5 ]
[ -5  5 ]
a b = 5-5i, det M(a) = 5
```

## Check

```ndsharp
Check(Subtract(Multiply(M(a), M(b)), M(a * b)).Cast<double>().All(v => Abs(v) < 1e-12), "product");
Check(Abs(Det(M(a)) - 5) < 1e-12, "determinant is |a|^2");
Check(Subtract(Transpose(M(a)), M(Complex.Conjugate(a))).Cast<double>().All(v => v == 0), "transpose is conjugate");
Console.WriteLine("the matrices behave as the numbers");
```

```text
the matrices behave as the numbers
```

### Answer

$\begin{bmatrix}2&-1\\1&2\end{bmatrix}$, with determinant $5 = |2+i|^2$.

## Limits

Only matrices of the shape (1) are numbers. A general $2\times2$ matrix also shears and mirrors.

## Exercises

1. $M(i)$?
2. Why do $M(z)$ and $M(w)$ commute?

### Solutions

1. $J$.
2. Because $zw = wz$.

## Summary

- Complex numbers are the turn-and-stretch matrices.
- Determinant is squared modulus; transpose is conjugate.
