# 18.8 Functions of a matrix

**Question.** What is the square root of $\begin{bmatrix}5&4\\4&5\end{bmatrix}$?

**You need:** 18.5, 14.2. **You get:** $f(A)$ for any function $f$.

## The picture

```ndsharp
double[,] A = Matrix([5, 4], [4, 5]);
var R = MatrixFunction(A, Sqrt);
var t = Linspace(0, 2 * PI, 200);
NewFigure(6, 6);
foreach (var (M, color, label) in new[] { (Identity(2), Gray, "circle"), (R, Blue, "sqrt(A)"), (A, Orange, "A") })
{
    var image = t.Map(a => Multiply(M, new[] { Cos(a), Sin(a) }));
    Plot(image.Map(p => p[0]), image.Map(p => p[1]), color, 2, label: label);
}
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For normal $A = U\Lambda U^\dagger$:

$$f(A) = U f(\Lambda) U^\dagger = \sum_k f(\lambda_k) P_k \tag{1}$$

## Compute

```ndsharp
Console.WriteLine("sqrt(A) =\n" + Show(R));
Console.WriteLine("log(A) =\n" + Show(MatrixFunction(A, Math.Log), "0.####"));
```

```text
sqrt(A) =
[ 2  1 ]
[ 1  2 ]
log(A) =
[ 1.0986  1.0986 ]
[ 1.0986  1.0986 ]
```

## Check

```ndsharp
Check(Subtract(Multiply(R, R), A).Cast<double>().All(v => Abs(v) < 1e-9), "R R = A");
Check(Subtract(R, Matrix([2, 1], [1, 2])).Cast<double>().All(v => Abs(v) < 1e-9), "2 1; 1 2");
Check(Subtract(Expm(MatrixFunction(A, Math.Log)), A).Cast<double>().All(v => Abs(v) < 1e-9), "exp of log");
Console.WriteLine("functions act on eigenvalues");
```

```text
functions act on eigenvalues
```

### Answer

$\begin{bmatrix}2&1\\1&2\end{bmatrix}$.

## Limits

There are three other symmetric square roots (other signs); this is the positive one. For non-normal matrices the definition needs more care.

## Exercises

1. $\log$ of a matrix with a zero eigenvalue?
2. $\cos^2A + \sin^2 A$?

### Solutions

1. Not defined.
2. $I$.

## Summary

- Apply $f$ to the eigenvalues, keep the eigenvectors.
