# 17.10 SVD against eigenvalues

**Question.** Can a matrix with both eigenvalues zero stretch a vector 10 times?

**You need:** 17.1, 14.5. **You get:** which tool answers which question.

## The picture

```ndsharp
double[,] A = Matrix([0, 10], [0, 0]);
var t = Linspace(0, 2 * PI, 400);
var image = t.Map(a => Multiply(A, new[] { Cos(a), Sin(a) }));
NewFigure(8, 3.5);
Circle();
Plot(image.Map(p => p[0]), image.Map(p => p[1]), Blue, 3, label: "image of the circle");
AxisEqual(); XLim(-11, 11); YLim(-3, 3); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

| | Eigenvalues | Singular values |
|---|---|---|
| Matrices | square | any |
| One basis or two | one, maybe skew | two, orthonormal |
| Answers | repeated application: $A^k$ | size of one application: $\|A\|$ |

They agree (in absolute value) exactly for normal matrices (18.5).

## Compute

```ndsharp
Console.WriteLine($"eigenvalues {Cx(Eig(A).Values)}");
Console.WriteLine($"singular values {Show(Svd(A).S, "0.##")}");
Console.WriteLine("A^2 =\n" + Show(Multiply(A, A)));
```

```text
eigenvalues [0  0]
singular values [10 0]
A^2 =
[ 0  0 ]
[ 0  0 ]
```

## Check

```ndsharp
Check(Eig(A).Values.All(z => z.Magnitude < 1e-9) && Abs(Svd(A).S[0] - 10) < 1e-9, "0 and 10");
Check(Multiply(A, new double[] { 0, 1 }).SequenceEqual(new double[] { 10, 0 }), "stretched ten times");
Console.WriteLine("eigenvalues do not measure size");
```

```text
eigenvalues do not measure size
```

### Answer

Yes: it sends $(0,1)$ to $(10,0)$, and then everything to zero at the second application.

## Limits

For large non-normal matrices, eigenvalues can badly mislead about short-term behaviour.

## Exercises

1. Which gives the rank reliably?
2. Which decides whether $A^k \to 0$?

### Solutions

1. The singular values.
2. The eigenvalues.

## Summary

- Eigenvalues describe the long run; singular values the single step.
