# 17.4 The four subspaces again, with orthonormal bases

**Question.** Give orthonormal bases of the four subspaces of $\begin{bmatrix}1&2\\2&4\\3&6\end{bmatrix}$.

**You need:** 7.6, 17.3. **You get:** all four at once.

## The picture

```ndsharp
double[,] A = Matrix([1, 2], [2, 4], [3, 6]);
var (U, S, Vt) = Svd(A);
NewFigure(6, 6);
var v1 = Row(Vt, 0); var v2 = Row(Vt, 1);
Arrow(v1, Blue, "row space"); Arrow(v2, Orange, "null space");
Circle();
AxisEqual(); XLim(-1.4, 1.4); YLim(-1.4, 1.4); Legend("lower right"); Title("the input plane");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $r$ non-zero singular values:

| Space | Basis |
|---|---|
| row space | $v_1, \dots, v_r$ |
| null space | $v_{r+1}, \dots, v_n$ |
| column space | $u_1, \dots, u_r$ |
| left null space | $u_{r+1}, \dots, u_m$ |

## Compute

```ndsharp
int rank = S.Count(s => s > 1e-9);
var u1 = Column(U, 0);
Console.WriteLine($"singular values {Show(S)}, rank {rank}");
Console.WriteLine($"row space {Show(v1)}, null space {Show(v2)}");
Console.WriteLine($"column space {Show(u1)}");
Console.WriteLine("left null space:\n" + Show(Orth(NullSpace(Transpose(A))), "0.####"));
```

```text
singular values [8.3666 0.0000], rank 1
row space [0.4472 0.8944], null space [0.8944 -0.4472]
column space [0.2673 0.5345 0.8018]
left null space:
[ -0.8944  -0.3586 ]
[  0.4472  -0.7171 ]
[       0   0.5976 ]
```

## Check

```ndsharp
Check(rank == 1 && Abs(S[0] - Sqrt(70)) < 1e-9, "rank 1, sqrt 70");
Check(Norm(Multiply(A, v2)) < 1e-9, "null space");
var left = Orth(NullSpace(Transpose(A)));
Check(Abs(Dot(u1, Column(left, 0))) < 1e-9 && Abs(Dot(u1, Column(left, 1))) < 1e-9, "perpendicular to the column space");
Console.WriteLine("four subspaces");
```

```text
four subspaces
```

### Answer

Row space $(1,2)/\sqrt5$, null space $(2,-1)/\sqrt5$, column space $(1,2,3)/\sqrt{14}$, and two unit vectors at right angles to it.

## Limits

Numerical rank depends on where "zero" is drawn.

## Exercises

1. Why $\sigma_1 = \sqrt{70}$?
2. Dimension of the left null space of a $5\times3$ of rank 2?

### Solutions

1. $|(1,2,3)|\cdot|(1,2)| = \sqrt{14}\sqrt5$.
2. 3.

## Summary

- The SVD hands out orthonormal bases for all four subspaces.
