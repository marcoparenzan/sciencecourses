# 6.7 Spaces whose vectors are polynomials and functions

**Question.** Can taking a derivative be written as a matrix?

**You need:** 6.5, 2.1. **You get:** linear maps on functions.

## The picture

```ndsharp
double[] x = Linspace(-1.5, 1.5, 200);
NewFigure();
Plot(x, x.Map(t => 1 + 2 * t + 3 * t * t + 4 * t * t * t), Blue, 2, label: "p");
Plot(x, x.Map(t => 2 + 6 * t + 12 * t * t), Orange, 2, label: "p'");
Grid(); XLim(-1.5, 1.5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Polynomials of degree at most 3 add and scale: a space of dimension 4 with basis $1, x, x^2, x^3$. The derivative is linear:

$$(ap + bq)' = a p' + b q' \tag{1}$$

So it has a matrix, whose columns are the derivatives of the basis: $0, 1, 2x, 3x^2$.

$$D = \begin{bmatrix}0&1&0&0\\0&0&2&0\\0&0&0&3\\0&0&0&0\end{bmatrix} \tag{2}$$

## Compute

```ndsharp
double[,] D = Matrix([0, 1, 0, 0], [0, 0, 2, 0], [0, 0, 0, 3], [0, 0, 0, 0]);
double[] p = [1, 2, 3, 4];
var dp = Multiply(D, p);
Console.WriteLine("p' = " + Show(dp, "0"));
Console.WriteLine("null space (constants):\n" + Show(NullSpace(D)));
Console.WriteLine($"rank {MatrixRank(D)}");
```

```text
p' = [2 6 12 0]
null space (constants):
[ 1 ]
[ 0 ]
[ 0 ]
[ 0 ]
rank 3
```

## Check

Against a numerical slope, and the fourth derivative:

```ndsharp
double P(double t) => p[0] + p[1] * t + p[2] * t * t + p[3] * t * t * t;
double slope = (P(0.7 + 1e-6) - P(0.7 - 1e-6)) / 2e-6;
double exact = dp[0] + dp[1] * 0.7 + dp[2] * 0.49;
Console.WriteLine($"slope {slope:0.####}, from D {exact:0.####}");
var D4 = Multiply(Multiply(D, D), Multiply(D, D));
Check(Abs(slope - exact) < 1e-5 && D4.Cast<double>().All(v => v == 0), "D^4 = 0");
```

```text
slope 12.08, from D 12.08
```

### Answer

Yes. On cubics it is the matrix (2); it flattens the constants and has rank 3.

## Limits

On all functions the derivative is still linear but no finite matrix holds it. On a grid it becomes a large sparse one (24.8).

## Exercises

1. Why is $D^4 = 0$?
2. Is integration from 0 a map from cubics to cubics?

### Solutions

1. The fourth derivative of a cubic vanishes.
2. No: it can reach degree 4.

## Summary

- Functions can be vectors.
- A linear operation on them becomes a matrix once a basis is chosen.
