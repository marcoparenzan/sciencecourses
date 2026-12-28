# 8.1 The same arrow, other numbers

**Question.** Anna describes positions with steps to the right and up. Bruno uses steps along $b_1 = (2, 1)$ and $b_2 = (-1, 1)$. Anna calls a point $(1, 5)$. What does Bruno call it?

**You need:** the columns of a matrix (2.1), the column picture (4.2). **You get:** the difference between an arrow and its coordinates.

## The picture

```ndsharp
double[] b1 = [2, 1], b2 = [-1, 1], v = [1, 5];
double[,] B = FromColumns(b1, b2);

NewFigure(9, 4.6);
Subplot(1, 2, 1);
TransformedGrid(Identity(2), extent: 6, color: "#d0d0d0");
Arrow([1.0, 0.0], Blue); Arrow([0.0, 1.0], Orange); Arrow(v, Black);
AxisEqual(); XLim(-3, 5); YLim(-1, 7); Title("Anna's grid");

Subplot(1, 2, 2);
TransformedGrid(B, extent: 5, color: "#d0d0d0");
Arrow(b1, Blue); Arrow(b2, Orange); Arrow(v, Black);
AxisEqual(); XLim(-3, 5); YLim(-1, 7); Title("Bruno's grid");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The black arrow is the same in the two panels. Only the grid under it is different, and the numbers that we read are the grid's.

| Symbol | Meaning |
|---|---|
| $v$ | the arrow |
| $b_1, b_2$ | a basis: two arrows not on one line |
| $B$ | the matrix whose columns are $b_1, b_2$ |
| $[v]_B$ | the coordinates of $v$ in the basis $B$ |

## Equations

The coordinates of $v$ in the basis $B$ are the two numbers $c_1, c_2$ with

$$v = c_1 b_1 + c_2 b_2 \tag{1}$$

In matrix form, with $[v]_B = (c_1, c_2)$:

$$v = B\,[v]_B \tag{2}$$

So $B$ translates **from Bruno's numbers to Anna's**. The other way needs the inverse:

$$[v]_B = B^{-1} v \tag{3}$$

In practice we do not build $B^{-1}$: we solve the system (2).

## Compute

```ndsharp
double[] c = Solve(B, v);
Console.WriteLine("B =\n" + Show(B));
Console.WriteLine("Bruno's coordinates: " + Show(c, "0.####"));
Console.WriteLine("B^-1 =\n" + Show(Inverse(B), "0.####"));
```

```text
B =
[ 2  -1 ]
[ 1   1 ]
Bruno's coordinates: [2 3]
B^-1 =
[  0.3333  0.3333 ]
[ -0.3333  0.6667 ]
```

Bruno walks 2 steps of $b_1$ and 3 of $b_2$:

```ndsharp
NewFigure();
TransformedGrid(B, extent: 5, color: "#d0d0d0");
Arrow(c[0] * b1[0], c[0] * b1[1], Blue, label: "2 b1");
Arrow(c[1] * b2[0], c[1] * b2[1], Orange, x0: c[0] * b1[0], y0: c[0] * b1[1], label: "3 b2");
Arrow(v, Black, label: "v");
AxisEqual(); XLim(-3, 6); YLim(-1, 7); Legend("upper left");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

Translate forward and back, for this arrow and for any other:

```ndsharp
Console.WriteLine("B c = " + Show(Multiply(B, c), "0.####"));
double[] w = [-4, 2.5];
double[] back = Multiply(B, Solve(B, w));
Console.WriteLine("there and back: " + Show(back, "0.####"));
Check(Norm(back.Map(w, (p, q) => p - q)) < 1e-12, "B (B^-1 w) = w");
```

```text
B c = [1 5]
there and back: [-4 2.5]
```

### Answer

Bruno calls the point $(2, 3)$.

## Limits

The two arrows of a basis must not lie on one line: then $B$ has no inverse, some points have no coordinates and others have many. Arrows that are nearly on one line form a basis, but coordinates in it become large and sensitive to rounding (20.2).

## Exercises

1. What does Bruno call the point that Anna calls $(2, 1)$?
2. Bruno says $(1, 1)$. Where is it for Anna?
3. Are $(1, 2)$ and $(-2, -4)$ a basis of the plane?

### Solutions

1. $(1, 0)$: it is $b_1$ itself.
2. $b_1 + b_2 = (1, 2)$.
3. No: the second is $-2$ times the first.

## Summary

- An arrow does not depend on a basis; its coordinates do.
- $B$, whose columns are the basis, turns coordinates into the arrow.
- $B^{-1}$ turns the arrow into coordinates.
- Next: the change of basis matrix between any two bases (8.2).
