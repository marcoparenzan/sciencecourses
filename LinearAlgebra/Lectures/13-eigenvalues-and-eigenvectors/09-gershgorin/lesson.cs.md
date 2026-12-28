# 13.9 Gershgorin's discs

**Question.** Without computing eigenvalues, can $\begin{bmatrix}5&1&0\\1&-4&1\\0&1&8\end{bmatrix}$ be singular?

**You need:** 13.2, 12.2. **You get:** bounds on eigenvalues at a glance.

## The picture

```ndsharp
double[,] A = Matrix([5, 1, 0], [1, -4, 1], [0, 1, 8]);
var radius = Arange(3).Map(i => Row(A, (int)i).Sum(Math.Abs) - Math.Abs(A[(int)i, (int)i]));
var w = Eig(A).Values;
NewFigure(9, 4);
for (int i = 0; i < 3; i++) Circle(radius[i], A[i, i], 0, Blue);
Plot(Real(w), Imag(w), Black, style: "o", label: "eigenvalues");
Plot([0], [0], Orange, style: "x", markerSize: 10, label: "zero");
AxisEqual(); XLim(-5, 11); YLim(-3, 3); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Every eigenvalue lies in some disc

$$|\lambda - a_{ii}| \le r_i = \sum_{j \ne i} |a_{ij}| \tag{1}$$

(take the largest component of the eigenvector in row $i$ of $Ax = \lambda x$). If no disc reaches 0, the matrix is invertible: this is **diagonal dominance**.

## Compute

```ndsharp
Console.WriteLine($"centres 5, -4, 8; radii {Show(radius, "0.##")}");
Console.WriteLine($"eigenvalues {Cx(w, "0.###")}");
```

```text
centres 5, -4, 8; radii [1 2 1]
eigenvalues [8.085  5.106  -4.191]
```

## Check

```ndsharp
foreach (var z in w) Check(Enumerable.Range(0, 3).Any(i => (z - A[i, i]).Magnitude <= radius[i] + 1e-9), "in a disc");
Check(Enumerable.Range(0, 3).All(i => Abs(A[i, i]) > radius[i]) && Abs(Det(A)) > 1, "invertible");
Console.WriteLine("0 is outside every disc");
```

```text
0 is outside every disc
```

### Answer

No: zero lies outside all three discs.

## Limits

A disc reaching 0 decides nothing: the matrix may still be invertible.

## Exercises

1. Discs of a diagonal matrix?
2. The same bound with columns?

### Solutions

1. Points: the eigenvalues themselves.
2. Also true, since $A^\mathsf{T}$ has the same eigenvalues.

## Summary

- Eigenvalues stay near the diagonal when the rest is small.
