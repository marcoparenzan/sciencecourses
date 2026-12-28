# 3.5 Associativity, powers, and the identity

**Question.** A wheel turns by $45°$ at each step. Where are the spokes after 10 steps?

**You need:** 3.1. **You get:** brackets that do not matter, powers of a matrix, and the matrix that does nothing.

## The picture

```ndsharp
double[,] R = Matrix([Cos(PI / 4), -Sin(PI / 4)], [Sin(PI / 4), Cos(PI / 4)]);
double[,] Power(double[,] M, int n)
{
    var result = Identity(M.GetLength(0));
    for (int i = 0; i < n; i++) result = Multiply(M, result);
    return result;
}
NewFigure();
for (int n = 0; n < 8; n++)
{
    var v = Multiply(Power(R, n), [1, 0]);
    Arrow(v, n == 0 ? Blue : n == 2 ? Orange : Gray);
    Plot([1.15 * v[0]], [1.15 * v[1]], Black, style: "o", markerSize: 3);
}
AxisEqual(); XLim(-1.5, 1.5); YLim(-1.5, 1.5); Title("the powers of R applied to (1, 0)");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Blue: the start, $R^0$. Orange: $R^2$, a quarter turn. $R^8$ brings the start back.

## Equations

Composition does not care about brackets:

$$(AB)C = A(BC) \tag{1}$$

because both mean: first $C$, then $B$, then $A$. So $A^n = A A \cdots A$ is well defined, and $A^m A^n = A^{m+n}$. The **identity** $I$ moves nothing:

$$AI = IA = A, \qquad A^0 = I \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("R^8 =\n" + Show(Power(R, 8), "0.####"));
Console.WriteLine("R^10 =\n" + Show(Power(R, 10), "0.####"));
```

```text
R^8 =
[ 1  0 ]
[ 0  1 ]
R^10 =
[ 0  -1 ]
[ 1   0 ]
```

The brackets change the cost, not the result. For $ABv$, computing $A(Bv)$ is much cheaper than $(AB)v$:

```ndsharp
int size = 1000;
Console.WriteLine($"(A B) v: {(long)size * size * size + (long)size * size} multiplications");
Console.WriteLine($"A (B v): {2L * size * size} multiplications");
```

```text
(A B) v: 1001000000 multiplications
A (B v): 2000000 multiplications
```

## Check

```ndsharp
var R2 = Power(R, 2);
Check(Power(R, 10).Cast<double>().Zip(R2.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "R^10 = R^2");
Console.WriteLine(Show(R2, "0.####"));
```

```text
[ 0  -1 ]
[ 1   0 ]
```

### Answer

As after 2 steps: $R^{10} = R^8 R^2 = R^2$, a quarter turn.

## Limits

Associative is not commutative: brackets may move, factors may not. Large powers are better computed with eigenvalues (14.2).

## Exercises

1. What is $S^{100}$ for the shear $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?
2. What is $P^{100}$ for a projection?

### Solutions

1. $\begin{bmatrix}1&100\\0&1\end{bmatrix}$.
2. $P$.

## Summary

- Brackets are free, order is not.
- $A^n$ is the movement done $n$ times.
- $I$ is the movement that does nothing.
