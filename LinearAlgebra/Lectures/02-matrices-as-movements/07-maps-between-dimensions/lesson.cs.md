# 2.7 Maps between different dimensions

**Question.** A drawing program shows a 3D cube on a flat screen with the matrix $\begin{bmatrix}1&0&-0.5\\0&1&-0.5\end{bmatrix}$. Where on the screen is the corner $(2, 2, 2)$?

**You need:** 2.1. **You get:** matrices that are not square, and how to read their shape.

## The picture

```ndsharp
double[,] M = Matrix([1, 0, -0.5], [0, 1, -0.5]);
double[][] corners = new double[8][];
for (int i = 0; i < 8; i++) corners[i] = [2 * (i & 1), 2 * ((i >> 1) & 1), 2 * ((i >> 2) & 1)];

NewFigure();
for (int i = 0; i < 8; i++)
    for (int bit = 1; bit < 8; bit *= 2)
        if ((i & bit) == 0)
        {
            var p = Multiply(M, corners[i]); var q = Multiply(M, corners[i | bit]);
            Plot([p[0], q[0]], [p[1], q[1]], Gray, 1);
        }
Arrow(Column(M, 0), Blue, label: "image of e1");
Arrow(Column(M, 1), Orange, label: "image of e2");
Arrow(Column(M, 2), Green, label: "image of e3");
var c = Multiply(M, [2, 2, 2]);
Plot([c[0]], [c[1]], Black, style: "o", markerSize: 9, label: "corner (2, 2, 2)");
AxisEqual(); XLim(-2, 3.5); YLim(-1.5, 3); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A matrix with $m$ rows and $n$ columns takes vectors with $n$ components to vectors with $m$:

$$A : \mathbb{R}^n \to \mathbb{R}^m, \qquad A \text{ is } m \times n \tag{1}$$

The reading of 2.1 does not change: **the columns are where the $n$ basis arrows land**, and there are $n$ of them, each in $\mathbb{R}^m$.

From 3D to 2D something must be lost: some non-zero direction is sent to zero. From 2D to 3D, the image is at most a plane.

## Compute

```ndsharp
Console.WriteLine("corner: " + Show(c));
Console.WriteLine("direction sent to zero:\n" + Show(NullSpace(M)));
```

```text
corner: [1.0000 1.0000]
direction sent to zero:
[ 0.5 ]
[ 0.5 ]
[   1 ]
```

A $3 \times 2$ matrix lays the plane into space:

```ndsharp
double[,] L = Matrix([1, 0], [0, 1], [1, 1]);
NewFigure(7, 6);
Space(3, 25, 25);
Plane(1, 1, -1, 0, Gray, 0.25);
for (int k = -2; k <= 2; k++)
{
    var a = Multiply(L, [k, -1.5]); var b = Multiply(L, [k, 1.5]);
    Plot3([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], Gray, 0.8);
    var e = Multiply(L, [-1.5, k]); var f = Multiply(L, [1.5, k]);
    Plot3([e[0], f[0]], [e[1], f[1]], [e[2], f[2]], Gray, 0.8);
}
Arrow3(Column(L, 0), Blue); Arrow3(Column(L, 1), Orange);
Title("the plane, placed in space");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

The hidden direction explains why points coincide on the screen:

```ndsharp
double[] hidden = Column(NullSpace(M), 0);
var moved = new double[] { 2, 2, 2 }.Map(hidden, (p, h) => p + 1.5 * h);
Console.WriteLine($"{Show(moved, "0.##")} is drawn at {Show(Multiply(M, moved), "0.##")}");
Check(Multiply(M, moved).SequenceEqual(c), "same place on the screen");
```

```text
[2.75 2.75 3.5] is drawn at [1 1]
```

### Answer

At $(1, 1)$.

## Limits

This oblique drawing is linear. A camera with perspective is not: far things shrink, which no single matrix on $(x, y, z)$ does (2.9 gives the trick).

## Exercises

1. What shape has a matrix from $\mathbb{R}^5$ to $\mathbb{R}^2$?
2. Which vector does $[1\;1\;1]$ send to zero, for instance?

### Solutions

1. $2 \times 5$.
2. $(1, -1, 0)$.

## Summary

- Shape $m \times n$: from $n$ dimensions to $m$.
- The columns are the images of the basis arrows.
- Going down in dimension loses directions; going up cannot fill the space.
