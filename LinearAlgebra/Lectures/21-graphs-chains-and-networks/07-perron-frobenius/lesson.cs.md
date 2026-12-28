# 21.7 Non-negative matrices: Perron-Frobenius

**Question.** Must a matrix with positive entries have a positive eigenvector?

**You need:** 13.8. **You get:** the theorem behind rankings and populations.

## The picture

The positive quadrant is mapped inside itself, narrower each time.

```ndsharp
double[,] A = Matrix([2, 1], [1, 3]);
NewFigure(6, 6);
double[] u = [1, 0], v = [0, 1];
foreach (var (color, k) in new[] { (Gray, 0), (Blue, 1), (Orange, 2), (Green, 3) })
{
    var a = Multiply(Power(A, k), u); var b = Multiply(Power(A, k), v);
    Arrow(a.Map(x => x / Norm(a)), color, $"after {k}"); Arrow(b.Map(x => x / Norm(b)), color);
}
AxisEqual(); XLim(-0.1, 1.3); YLim(-0.1, 1.3); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For a matrix with all entries positive:

1. the spectral radius is itself an eigenvalue, simple and strictly larger in size than the others;
2. its eigenvector can be taken positive;
3. no other eigenvector is positive.

$$\min_i \sum_j a_{ij} \le \rho(A) \le \max_i \sum_j a_{ij} \tag{1}$$

## Compute

```ndsharp
var (w, V) = Eig(A);
Console.WriteLine($"eigenvalues {Cx(w)}");
Console.WriteLine("eigenvectors:\n" + Show(V));
```

```text
eigenvalues [3.618  1.382]
eigenvectors:
[ 0.5257   0.8507 ]
[ 0.8507  -0.5257 ]
```

## Check

```ndsharp
Check(V[0, 0].Real > 0 && V[1, 0].Real > 0 && V[0, 1].Real * V[1, 1].Real < 0, "one positive, one mixed");
Check(w[0].Real >= 3 && w[0].Real <= 4 && w[0].Magnitude > w[1].Magnitude, "between the row sums");
Console.WriteLine("Perron eigenvalue");
```

```text
Perron eigenvalue
```

### Answer

Yes, exactly one up to scale, belonging to the largest eigenvalue.

## Limits

With zeros allowed one needs the matrix to be irreducible, and for strict dominance also aperiodic.

## Exercises

1. $\rho$ of a stochastic matrix?
2. Does $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ have a strictly dominant eigenvalue?

### Solutions

1. 1.
2. No: $1$ and $-1$.

## Summary

- Positivity guarantees a leading, positive direction.
