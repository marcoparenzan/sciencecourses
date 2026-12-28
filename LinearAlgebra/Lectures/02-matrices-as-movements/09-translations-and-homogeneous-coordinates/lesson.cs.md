# 2.9 Translations and homogeneous coordinates

**Question.** Turn the point $(3, 1)$ by $90°$ about the point $(2, 1)$, not about the origin. Can one matrix do it?

**You need:** 2.2, 2.4. **You get:** the trick that turns translations into matrices, used by all computer graphics.

## The picture

A translation is not linear: it moves the origin. But put the plane at height 1 in space. A **shear** of space slides that level sideways:

```ndsharp
double[,] T = Matrix([1, 0, 2], [0, 1, 1], [0, 0, 1]);
double[][] square = [[0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1], [0, 0, 1]];

NewFigure(7, 6);
Space(2.5, 18, -70);
Plot3(square.Map(p => p[0]), square.Map(p => p[1]), square.Map(p => p[2]), Gray, 2, label: "on the level z = 1");
var moved = square.Map(p => Multiply(T, p));
Plot3(moved.Map(p => p[0]), moved.Map(p => p[1]), moved.Map(p => p[2]), Blue, 2, label: "after the shear");
foreach (var p in square) Plot3([0, p[0]], [0, p[1]], [0, p[2]], "#cccccc", 0.8);
Point3([0, 0, 0], Black);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A point $(x, y)$ is written $(x, y, 1)$: **homogeneous coordinates**. Then

$$\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}\begin{bmatrix}x\\y\\1\end{bmatrix} = \begin{bmatrix}x + t_x\\y + t_y\\1\end{bmatrix} \tag{1}$$

To turn about $c$: bring $c$ to the origin, turn, bring it back:

$$M = T(c)\;R(\theta)\;T(-c) \tag{2}$$

read from right to left.

## Compute

```ndsharp
double[,] Shift(double x, double y) => Matrix([1, 0, x], [0, 1, y], [0, 0, 1]);
double[,] Turn = Matrix([0, -1, 0], [1, 0, 0], [0, 0, 1]);
double[,] M = Multiply(Shift(2, 1), Multiply(Turn, Shift(-2, -1)));
Console.WriteLine(Show(M));
double[] q = Multiply(M, [3, 1, 1]);
Console.WriteLine("(3, 1) goes to " + Show(q));

NewFigure();
Plot([2], [1], Black, style: "o", label: "centre");
Arrow(1, 0, Blue, x0: 2, y0: 1, label: "before");
Arrow(q[0] - 2, q[1] - 1, Orange, x0: 2, y0: 1, label: "after");
AxisEqual(); Grid(); XLim(0, 4); YLim(0, 3); Legend("upper left");
ShowFigure();
```

```text
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2.0000 2.0000 1.0000]
```

![Figure 2](lesson.cs_images/cell-004-1.png)

## Check

The centre does not move, and the distance to it is kept:

```ndsharp
Console.WriteLine("centre goes to " + Show(Multiply(M, [2, 1, 1])));
Check(Multiply(M, [2, 1, 1]).SequenceEqual(new double[] { 2, 1, 1 }), "centre fixed");
Check(q.SequenceEqual(new double[] { 2, 2, 1 }), "(2, 2)");
```

```text
centre goes to [2.0000 1.0000 1.0000]
```

### Answer

Yes: one 3×3 matrix. The point goes to $(2, 2)$.

## Limits

The price is one extra coordinate. In space we use 4×4 matrices, and the same extra coordinate then also gives perspective.

## Exercises

1. What is the inverse of $T(t_x, t_y)$?
2. Is the matrix $M$ a rotation of the plane in the sense of 2.4?

### Solutions

1. $T(-t_x, -t_y)$.
2. No: it does not keep the origin. It is a rotation followed by a translation.

## Summary

- A translation is a shear one dimension higher.
- Append a 1 to the point; put the shift in the last column.
- Any rigid movement is then one matrix, and they multiply.
