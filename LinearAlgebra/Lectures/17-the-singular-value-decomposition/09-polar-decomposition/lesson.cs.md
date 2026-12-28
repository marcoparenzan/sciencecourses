# 17.9 Polar decomposition

**Question.** What is the closest rotation to $\begin{bmatrix}1&1\\0&1\end{bmatrix}$?

**You need:** 17.3, 12.5. **You get:** $A = QP$, the matrix version of $re^{i\theta}$.

## The picture

```ndsharp
double[,] A = Matrix([1, 1], [0, 1]);
var (U, S, Vt) = Svd(A);
var Q = Multiply(U, Vt);
var P = Multiply(Transpose(Vt), Multiply(Matrix([S[0], 0], [0, S[1]]), Vt));
var square = new[] { new double[] { 0, 0 }, [1, 0], [1, 1], [0, 1] };
NewFigure(6, 6);
foreach (var (M, color, label) in new[] { (Identity(2), Gray, "square"), (P, Blue, "P: stretched"), (A, Orange, "Q P: then turned") })
{
    var image = square.Map(p => Multiply(M, p));
    Polygon(image.Map(p => p[0]), image.Map(p => p[1]), color, label: label);
}
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A = U\Sigma V^\mathsf{T} = \underbrace{(UV^\mathsf{T})}_{Q}\ \underbrace{(V\Sigma V^\mathsf{T})}_{P} \tag{1}$$

$Q$ orthogonal, $P = \sqrt{A^\mathsf{T}A}$ symmetric and not negative. $Q$ is the orthogonal matrix closest to $A$.

## Compute

```ndsharp
Console.WriteLine("Q =\n" + Show(Q, "0.####"));
Console.WriteLine("P =\n" + Show(P, "0.####"));
Console.WriteLine($"turn of Q: {Degrees(Atan2(Q[1, 0], Q[0, 0])):0.##} degrees");
```

```text
Q =
[  0.8944  0.4472 ]
[ -0.4472  0.8944 ]
P =
[ 0.8944  0.4472 ]
[ 0.4472  1.3416 ]
turn of Q: -26.57 degrees
```

## Check

```ndsharp
Check(Subtract(Multiply(Q, P), A).Cast<double>().All(v => Abs(v) < 1e-9), "A = QP");
var root = MatrixFunction(Multiply(Transpose(A), A), Sqrt);
Check(Subtract(root, P).Cast<double>().All(v => Abs(v) < 1e-9), "P = sqrt(A^T A)");
Check(Abs(Degrees(Atan2(Q[1, 0], Q[0, 0])) + Degrees(Atan(0.5))) < 1e-9, "turn of -26.57");
Console.WriteLine("closest rotation");
```

```text
closest rotation
```

### Answer

The turn by $-\arctan\tfrac12 \approx -26.57^\circ$.

## Limits

If $\det A < 0$, $Q$ contains a mirror.

## Exercises

1. Polar decomposition of a positive definite matrix?
2. For the complex number $z$?

### Solutions

1. $Q = I$.
2. $e^{i\arg z}\cdot|z|$.

## Summary

- Any matrix is a symmetric stretch followed by a rotation or mirror.
