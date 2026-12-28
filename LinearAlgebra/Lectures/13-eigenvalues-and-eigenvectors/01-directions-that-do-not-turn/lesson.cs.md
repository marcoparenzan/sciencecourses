# 13.1 Directions that do not turn

**Question.** Which arrows does $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ only stretch?

**You need:** 2.1, 7.2. **You get:** eigenvectors and eigenvalues.

## The picture

Send arrows of the unit circle through the matrix: most of them turn.

```ndsharp
double[,] A = Matrix([2, 1], [1, 2]);
NewFigure(6, 6);
Circle();
foreach (var t in Linspace(0, 2 * PI, 17))
{
    double[] v = [Cos(t), Sin(t)];
    var w = Multiply(A, v);
    Plot([v[0], w[0]], [v[1], w[1]], Gray, 0.8);
}
double s = Sqrt(0.5);
Arrow(3 * s, 3 * s, Blue, label: "stretched 3 times"); Arrow(s, -s, Orange, label: "unchanged");
AxisEqual(); XLim(-3.5, 3.5); YLim(-3.5, 3.5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A non-zero $x$ is an **eigenvector** with **eigenvalue** $\lambda$ when

$$Ax = \lambda x \tag{1}$$

that is $(A - \lambda I)x = 0$: $x$ is in the null space of $A - \lambda I$. So (1) has a solution exactly when

$$\det(A - \lambda I) = 0 \tag{2}$$

## Compute

```ndsharp
var (values, vectors) = Eig(A);
Console.WriteLine($"eigenvalues {Cx(values)}");
Console.WriteLine("eigenvectors in the columns:\n" + Show(vectors));
```

```text
eigenvalues [3  1]
eigenvectors in the columns:
[ 0.7071   0.7071 ]
[ 0.7071  -0.7071 ]
```

## Check

```ndsharp
Check((values[0] - 3).Magnitude < 1e-9 && (values[1] - 1).Magnitude < 1e-9, "3 and 1");
Check(Norm(Multiply(A, new double[] { 1, 1 }).Map(new double[] { 3, 3 }, (p, q) => p - q)) == 0, "(1,1) is stretched by 3");
Check(Norm(Multiply(A, new double[] { 1, -1 }).Map(new double[] { 1, -1 }, (p, q) => p - q)) == 0, "(1,-1) is unchanged");
Console.WriteLine("two directions that do not turn");
```

```text
two directions that do not turn
```

### Answer

The arrows along $(1,1)$, stretched 3 times, and along $(1,-1)$, left as they are.

## Limits

Eigenvectors are directions: any non-zero multiple serves. The zero vector is excluded.

## Exercises

1. Eigenvalues of $2I$?
2. If $Ax = \lambda x$, what is $A^2x$?

### Solutions

1. 2, twice; every direction.
2. $\lambda^2 x$.

## Summary

- Eigenvector: a direction the movement keeps.
- Eigenvalue: the stretch along it.
