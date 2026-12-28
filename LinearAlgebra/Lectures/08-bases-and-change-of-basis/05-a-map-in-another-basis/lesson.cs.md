# 8.5 A linear map in another basis: B⁻¹AB

**Question.** The mirror on the line through $(2, 1)$ has the matrix $\begin{bmatrix}0.6&0.8\\0.8&-0.6\end{bmatrix}$. In which basis does it become simple?

**You need:** 2.3, 8.2. **You get:** how the matrix of a map changes when the basis changes.

## The picture

```ndsharp
double[,] A = Matrix([0.6, 0.8], [0.8, -0.6]);
double[,] B = Matrix([2, -1], [1, 2]);

NewFigure();
Plot([-3, 4], [-1.5, 2], Black, 1, "--", label: "mirror");
Arrow(Column(B, 0), Blue, label: "b1, on the mirror");
Arrow(Column(B, 1), Orange, label: "b2, across it");
Arrow(Multiply(A, Column(B, 1)), Green, label: "image of b2");
AxisEqual(); Grid(); XLim(-3, 4); YLim(-3, 3); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

In the basis made of one arrow along the mirror and one across it, the movement is: keep the first, reverse the second.

## Equations

To apply the map to coordinates in $B$: translate to the standard basis, move, translate back.

$$M = B^{-1} A B \tag{1}$$

Read right to left: $B$ then $A$ then $B^{-1}$. Column $j$ of $M$ is $A b_j$ written in the basis $B$.

## Compute

```ndsharp
double[,] M = Multiply(Inverse(B), Multiply(A, B));
Console.WriteLine("B^-1 A B =\n" + Show(M, "0.####"));
```

```text
B^-1 A B =
[ 1   0 ]
[ 0  -1 ]
```

## Check

Follow one arrow by both roads:

```ndsharp
double[] coordinates = [1.5, -2];
var road1 = Multiply(A, Multiply(B, coordinates));
var road2 = Multiply(B, Multiply(M, coordinates));
Console.WriteLine($"{Show(road1, "0.####")} and {Show(road2, "0.####")}");
Check(Norm(road1.Map(road2, (p, q) => p - q)) < 1e-12, "same arrow");
Check(Abs(M[0, 0] - 1) < 1e-12 && Abs(M[1, 1] + 1) < 1e-12 && Abs(M[0, 1]) < 1e-12 && Abs(M[1, 0]) < 1e-12, "diag(1, -1)");
```

```text
[1 5.5] and [1 5.5]
```

### Answer

In the basis $(2,1)$, $(-1,2)$ the mirror is $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$.

## Limits

Not every map has a basis in which it is diagonal: a shear has none (14.5).

## Exercises

1. What is the matrix of the identity in any basis?
2. In the same basis, what is the projection onto the mirror line?

### Solutions

1. $I$.
2. $\operatorname{diag}(1, 0)$.

## Summary

- Same map, new basis: $B^{-1}AB$.
- A good basis turns a full matrix into a diagonal one.
