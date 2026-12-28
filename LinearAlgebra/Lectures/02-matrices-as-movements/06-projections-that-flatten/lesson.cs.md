# 2.6 Projections that flatten

**Question.** The sun shines at right angles onto the line $y = x$. Where is the shadow of the point $(3, 1)$?

**You need:** 1.5, 2.1. **You get:** a matrix that loses information, and recognises itself when repeated.

## The picture

```ndsharp
double[,] P = Matrix([0.5, 0.5], [0.5, 0.5]);

NewFigure();
Plot([-3, 4], [-3, 4], Black, 1, "--", label: "y = x");
Seed(4);
for (int i = 0; i < 25; i++)
{
    double[] v = [6 * Rand() - 2, 6 * Rand() - 2];
    var s = Multiply(P, v);
    Plot([v[0], s[0]], [v[1], s[1]], Gray, 0.8);
    Plot([v[0]], [v[1]], Gray, style: "o", markerSize: 4);
}
Arrow([3.0, 1.0], Orange, label: "(3, 1)");
Arrow(Multiply(P, [3, 1]), Blue, label: "shadow", width: 3);
AxisEqual(); XLim(-3, 5); YLim(-3, 5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Every point falls onto the line. The plane becomes a line.

## Equations

With $u$ a unit vector along the line, the shadow is $(u\cdot v)\,u$ (1.5). Its columns are the shadows of the basis arrows:

$$P = \begin{bmatrix} u_1 u_1 & u_1 u_2 \\ u_2 u_1 & u_2 u_2 \end{bmatrix} \tag{1}$$

For $y = x$, $u = (1,1)/\sqrt2$ and every entry is $1/2$. A point already on the line does not move, so

$$P^2 = P \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("shadow of (3, 1): " + Show(Multiply(P, [3, 1])));
Console.WriteLine("P P =\n" + Show(Multiply(P, P)));
Console.WriteLine("sent to zero:\n" + Show(NullSpace(P)));
Console.WriteLine($"rank {MatrixRank(P)}, determinant {Det(P)}");
```

```text
shadow of (3, 1): [2.0000 2.0000]
P P =
[ 0.5  0.5 ]
[ 0.5  0.5 ]
sent to zero:
[ -1 ]
[  1 ]
rank 1, determinant 0
```

## Check

Many points share one shadow, so no matrix can undo the projection:

```ndsharp
foreach (var v in new[] { new double[] { 3, 1 }, [1, 3], [2, 2], [4, 0] })
    Console.WriteLine($"{Show(v)} -> {Show(Multiply(P, v))}");
Check(Multiply(P, [3, 1]).SequenceEqual(Multiply(P, [1, 3])), "two points, one shadow");
```

```text
[3.0000 1.0000] -> [2.0000 2.0000]
[1.0000 3.0000] -> [2.0000 2.0000]
[2.0000 2.0000] -> [2.0000 2.0000]
[4.0000 0.0000] -> [2.0000 2.0000]
```

### Answer

At $(2, 2)$.

## Limits

This is the **perpendicular** projection. Oblique projections also satisfy $P^2 = P$, along slanted rays (9.5 tells them apart).

## Exercises

1. Write the projection onto the $x$ axis.
2. What does it send to zero?

### Solutions

1. $\begin{bmatrix}1&0\\0&0\end{bmatrix}$.
2. The whole $y$ axis.

## Summary

- A projection flattens space onto a smaller set.
- Doing it twice changes nothing: $P^2 = P$.
- It cannot be inverted.
