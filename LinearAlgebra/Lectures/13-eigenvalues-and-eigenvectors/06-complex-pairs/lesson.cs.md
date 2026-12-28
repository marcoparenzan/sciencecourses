# 13.6 Complex pairs: a rotation in disguise

**Question.** What does $\begin{bmatrix}1&-2\\1&-1\end{bmatrix}$ do when repeated?

**You need:** 13.5, 8.6. **You get:** the turn hidden in a real matrix.

## The picture

```ndsharp
double[,] A = Matrix([1, -2], [1, -1]);
double[] x = [2, 1];
var orbit = new List<double[]> { x };
for (int k = 0; k < 4; k++) orbit.Add(Multiply(A, orbit[^1]));
NewFigure(6, 6);
Plot(orbit.Select(p => p[0]).ToArray(), orbit.Select(p => p[1]).ToArray(), Gray, style: "--");
foreach (var p in orbit[..4]) Arrow(p, Blue);
AxisEqual(); XLim(-3, 3); YLim(-3, 3); Grid(); Title("four steps and back");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Let $\lambda = a - bi$ ($b \ne 0$) with eigenvector $u + iv$. With $P = [u\ v]$:

$$A = P\begin{bmatrix}a&-b\\b&a\end{bmatrix}P^{-1} \tag{1}$$

In the basis $u, v$ the movement is the complex number $a + bi$: a turn by its angle and a stretch by $|\lambda|$. Here $\lambda = \pm i$, so it is a quarter turn on an ellipse.

## Compute

```ndsharp
var (w, V) = Eig(A);
var pair = Column(V, 1);                      // the eigenvalue with negative imaginary part
double a = w[1].Real, b = -w[1].Imaginary;
var P = FromColumns(Real(pair), Imag(pair));
var C = Matrix([a, -b], [b, a]);
Console.WriteLine($"eigenvalues {Cx(w, "0.####")}");
Console.WriteLine("P C P^-1 =\n" + Show(Multiply(Multiply(P, C), Inverse(P)), "0.####"));
```

```text
eigenvalues [i  -i]
P C P^-1 =
[ 1  -2 ]
[ 1  -1 ]
```

## Check

```ndsharp
Check(Subtract(Multiply(Multiply(P, C), Inverse(P)), A).Cast<double>().All(v => Abs(v) < 1e-9), "A = P C P^-1");
Check(Norm(orbit[4].Map(x, (p, q) => p - q)) == 0, "period 4");
Console.WriteLine("a quarter turn in a skew basis");
```

```text
a quarter turn in a skew basis
```

### Answer

It moves points around an ellipse, returning after four steps: $A^4 = I$.

## Limits

If $|\lambda| \ne 1$ the orbit is a spiral, inward or outward.

## Exercises

1. $A^2$ for this matrix?
2. What orbit has $|\lambda| < 1$?

### Solutions

1. $-I$.
2. A spiral towards the origin.

## Summary

- A complex pair is a turn and a stretch, seen in a skew basis.
