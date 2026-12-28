# 9.5 Projection matrices

**Question.** $\begin{bmatrix}1&1\\0&0\end{bmatrix}$ satisfies $P^2 = P$. Is it the closest-point projection?

**You need:** 9.4. **You get:** orthogonal and oblique projections told apart.

## The picture

```ndsharp
double[,] oblique = Matrix([1, 1], [0, 0]);
double[,] straight = Matrix([1, 0], [0, 0]);
NewFigure(10, 4);
foreach (var (k, P, title) in new[] { (1, straight, "orthogonal"), (2, oblique, "oblique") })
{
    Subplot(1, 2, k);
    Plot([-2, 5], [0, 0], Black, 1);
    foreach (var v in new[] { new double[] { 1, 2 }, [3, 1], [-1, 1.5], [2, -1] })
    {
        var s = Multiply(P, v);
        Plot([v[0], s[0]], [v[1], s[1]], Gray, 1);
        Plot([v[0]], [v[1]], Blue, style: "o"); Plot([s[0]], [s[1]], Orange, style: "o");
    }
    Grid(); AxisEqual(); XLim(-2, 5); YLim(-2, 3); Title(title);
}
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$P^2 = P \quad (\text{projection}), \qquad P^\mathsf{T} = P \quad (\text{orthogonal}) \tag{1}$$

The eigenvalues are only 0 and 1, and the rank equals the trace. $I - P$ is the projection onto what $P$ discards.

## Compute

```ndsharp
foreach (var P in new[] { straight, oblique })
{
    Console.WriteLine(Show(P) + $"\n  P^2 = P: {Multiply(P, P).Cast<double>().SequenceEqual(P.Cast<double>())}, symmetric: {Transpose(P).Cast<double>().SequenceEqual(P.Cast<double>())}, rank {MatrixRank(P)}, trace {P[0, 0] + P[1, 1]}");
}
```

```text
[ 1  0 ]
[ 0  0 ]
  P^2 = P: True, symmetric: True, rank 1, trace 1
[ 1  1 ]
[ 0  0 ]
  P^2 = P: True, symmetric: False, rank 1, trace 1
```

## Check

The oblique one does not give the closest point:

```ndsharp
double[] v = [1, 2];
double near = Norm(v.Map(Multiply(straight, v), (a, b) => a - b));
double far = Norm(v.Map(Multiply(oblique, v), (a, b) => a - b));
Console.WriteLine($"distances: {near:0.####} and {far:0.####}");
Check(near < far && Multiply(oblique, oblique).Cast<double>().SequenceEqual(oblique.Cast<double>()), "a projection, but not the closest");
```

```text
distances: 2 and 2.8284
```

### Answer

No: it projects onto the $x$ axis along a slanted direction. It is not symmetric.

## Limits

In the rest of the course "projection" means orthogonal unless said otherwise.

## Exercises

1. Show that $(I-P)^2 = I - P$.
2. What is $\det P$ for $P \neq I$?

### Solutions

1. $I - 2P + P^2 = I - P$.
2. 0.

## Summary

- $P^2 = P$ is a projection; with $P^\mathsf{T} = P$ it is orthogonal.
