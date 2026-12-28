# 16.1 Real eigenvalues, perpendicular eigenvectors

**Question.** Why can a symmetric matrix not rotate?

**You need:** 13.1, 9.1. **You get:** the two properties of $A^\mathsf{T} = A$.

## The picture

```ndsharp
double[,] A = Matrix([3, 1], [1, 2]);
var (w, Q) = EigSymmetric(A);
var t = Linspace(0, 2 * PI, 200);
var image = t.Map(a => Multiply(A, new[] { Cos(a), Sin(a) }));
NewFigure(6, 6);
Circle();
Plot(image.Map(p => p[0]), image.Map(p => p[1]), Gray, 2);
Arrow(Column(Q, 0).Map(v => w[0] * v), Blue, "first"); Arrow(Column(Q, 1).Map(v => w[1] * v), Orange, "second");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For real symmetric $A$: with $Av = \lambda v$, the number $\bar v^\mathsf{T}Av$ equals its own conjugate, so $\lambda$ is **real**. And if $\lambda_1 \ne \lambda_2$,

$$\lambda_1 v_1^\mathsf{T}v_2 = (Av_1)^\mathsf{T}v_2 = v_1^\mathsf{T}Av_2 = \lambda_2 v_1^\mathsf{T}v_2 \tag{1}$$

so $v_1^\mathsf{T}v_2 = 0$: **perpendicular**.

## Compute

```ndsharp
Console.WriteLine($"eigenvalues {Show(w)}");
Console.WriteLine($"dot of the eigenvectors: {Dot(Column(Q, 0), Column(Q, 1)):0.##########}");
```

```text
eigenvalues [3.6180 1.3820]
dot of the eigenvectors: -0
```

## Check

```ndsharp
Check(Abs(Dot(Column(Q, 0), Column(Q, 1))) < 1e-9, "perpendicular");
Check(Abs(w[0] - (5 + Sqrt(5)) / 2) < 1e-9, "real root");
Console.WriteLine("a stretch along perpendicular axes");
```

```text
a stretch along perpendicular axes
```

### Answer

A rotation has complex eigenvalues; a symmetric matrix has only real ones, with perpendicular directions.

## Limits

A non-symmetric matrix may have real eigenvalues too, but then the directions are generally skew.

## Exercises

1. Is $A^\mathsf{T}A$ symmetric?
2. Sum of symmetric matrices?

### Solutions

1. Yes, always.
2. Symmetric.

## Summary

- Symmetric: real stretches along perpendicular axes.
