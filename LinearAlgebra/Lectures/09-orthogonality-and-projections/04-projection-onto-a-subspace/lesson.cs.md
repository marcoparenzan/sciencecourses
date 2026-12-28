# 9.4 Projection onto a plane and onto a subspace

**Question.** Which point of the plane spanned by $(1,0,1)$ and $(0,1,1)$ is closest to $b = (1,2,6)$?

**You need:** 9.3, 3.8. **You get:** the normal equations.

## The picture

```ndsharp
double[,] A = Matrix([1, 0], [0, 1], [1, 1]);
double[] b = [1, 2, 6];
var AtA = Multiply(Transpose(A), A);
var xhat = Solve(AtA, Multiply(Transpose(A), b));
var p = Multiply(A, xhat);
NewFigure(7, 6);
Space(5.5, 30, -70);
Plane(1, 1, -1, 0, Gray, 0.35);
Arrow3(Column(A, 0), Blue); Arrow3(Column(A, 1), Orange);
Arrow3(b, Black, label: "b"); Arrow3(p, Green, label: "p");
Plot3([p[0], b[0]], [p[1], b[1]], [p[2], b[2]], Black, 1.5, "--");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The point of $C(A)$ is $p = A\hat x$. The error must be at right angles to **every** column: $A^\mathsf{T}(b - A\hat x) = 0$. These are the **normal equations**:

$$A^\mathsf{T}A\,\hat x = A^\mathsf{T}b \tag{1}$$

With independent columns, $A^\mathsf{T}A$ is invertible and $P = A(A^\mathsf{T}A)^{-1}A^\mathsf{T}$.

## Compute

```ndsharp
Console.WriteLine("A^T A =\n" + Show(AtA));
Console.WriteLine($"x = {Show(xhat, "0.##")}, p = {Show(p, "0.##")}");
var e = b.Map(p, (u, v) => u - v);
Console.WriteLine($"e = {Show(e, "0.##")}");
```

```text
A^T A =
[ 2  1 ]
[ 1  2 ]
x = [2 3], p = [2 3 5]
e = [-1 -1 1]
```

## Check

```ndsharp
Console.WriteLine("A^T e = " + Show(Multiply(Transpose(A), e), "0.##"));
Check(Norm(Multiply(Transpose(A), e)) < 1e-12, "perpendicular");
Check(Norm(p.Map(new double[] { 2, 3, 5 }, (u, v) => u - v)) < 1e-12, "(2, 3, 5)");
```

```text
A^T e = [0 0]
```

### Answer

$p = (2,3,5)$, that is $2a_1 + 3a_2$.

## Limits

$A$ is not square, so $A^{-1}$ does not exist and (1) cannot be simplified. Forming $A^\mathsf{T}A$ loses accuracy (20.4).

## Exercises

1. What is $P$ when $A$ is square and invertible?
2. When is $\hat x$ not unique?

### Solutions

1. $I$.
2. When the columns are dependent.

## Summary

- Error ⊥ column space.
- $A^\mathsf{T}A\hat x = A^\mathsf{T}b$.
