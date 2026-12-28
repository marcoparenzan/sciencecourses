# 4.7 Solving is running a movement backwards

**Question.** A movement has taken some point to $(1, 5)$. Which point was it?

**You need:** 3.6, 4.2. **You get:** the third view of a system, as a preimage.

## The picture

```ndsharp
double[,] A = Matrix([2, -1], [1, 1]);
double[] b = [1, 5];
double[] x = Solve(A, b);

NewFigure(9, 4.5);
Subplot(1, 2, 1); TransformedGrid(Identity(2), extent: 4, color: "#d0d0d0"); Arrow(x, Blue, label: "x, unknown"); AxisEqual(); XLim(-3, 6); YLim(-1, 7); Legend("lower right"); Title("before");
Subplot(1, 2, 2); TransformedGrid(A, extent: 4, color: "#d0d0d0"); Arrow(b, Black, label: "b, seen"); AxisEqual(); XLim(-3, 6); YLim(-1, 7); Legend("lower right"); Title("after A");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$A x = b \quad\Longleftrightarrow\quad x = A^{-1}b \qquad (\det A \neq 0) \tag{1}$$

If $A$ is singular the movement has flattened the space: either nothing was sent to $b$, or a whole line or plane was.

## Compute

```ndsharp
Console.WriteLine("x = " + Show(x, "0.####"));
Console.WriteLine("A^-1 b = " + Show(Multiply(Inverse(A), b), "0.####"));
```

```text
x = [2 3]
A^-1 b = [2 3]
```

The points that land inside a square of side 1 around $b$ form a parallelogram:

```ndsharp
double[] qx = [0.5, 1.5, 1.5, 0.5], qy = [4.5, 4.5, 5.5, 5.5];
var Ai = Inverse(A);
var px = qx.Map(qy, (p, q) => Ai[0, 0] * p + Ai[0, 1] * q);
var py = qx.Map(qy, (p, q) => Ai[1, 0] * p + Ai[1, 1] * q);
NewFigure();
Polygon(qx, qy, Orange, 0.6, "square around b");
Polygon(px, py, Blue, 0.6, "where it came from");
Arrow(x, Blue); Arrow(b, Black);
Grid(); AxisEqual(); XLim(-1, 4); YLim(0, 6.5); Legend("lower right");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

```ndsharp
foreach (var i in Arange(4).Map(v => (int)v))
{
    var back = Multiply(A, [px[i], py[i]]);
    Check(Abs(back[0] - qx[i]) < 1e-12 && Abs(back[1] - qy[i]) < 1e-12, "corner returns");
}
Console.WriteLine("every corner returns to the square");
```

```text
every corner returns to the square
```

### Answer

The point $(2, 3)$.

## Limits

The size of the preimage compared with the target shows how errors in $b$ travel to $x$: here it shrinks, near singularity it grows enormously (4.8).

## Exercises

1. Which point goes to $(0, 0)$?
2. How large is the area of the parallelogram above?

### Solutions

1. The origin, since $A$ is invertible.
2. $1/\det A = 1/3$.

## Summary

- Solving $Ax = b$ asks which point was moved to $b$.
- Invertible: exactly one.
