# 26.4 Computer graphics and games

**Question.** How does one matrix turn a shape about a point that is not the origin?

**You need:** 2.3, 3.1, 8.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Move, turn, scale a shape | homogeneous matrices | composition (3.1) |
| Camera and perspective | 4×4 projection matrix | division by the last coordinate |
| 3D orientation of objects | rotation matrix | axis and angle (15.10) |
| Skeletons and hierarchies | product along the chain | change of basis (8.6) |
| Lighting | dot products with the normal | projection (9.3) |

## The picture

```ndsharp
double[,] Shift(double x, double y) => Matrix([1, 0, x], [0, 1, y], [0, 0, 1]);
double[,] Turn(double a) => Matrix([Cos(a), -Sin(a), 0], [Sin(a), Cos(a), 0], [0, 0, 1]);
var M = Multiply(Shift(2, 1), Multiply(Turn(PI / 2), Shift(-2, -1)));
var shape = new[] { new double[] { 2, 1, 1 }, [3, 1, 1], [3, 1.5, 1], [2, 1.5, 1] };
var moved = shape.Map(p => Multiply(M, p));
NewFigure(6, 6);
Polygon(shape.Map(p => p[0]), shape.Map(p => p[1]), Blue, label: "before");
Polygon(moved.Map(p => p[0]), moved.Map(p => p[1]), Orange, label: "after");
Plot([2], [1], Black, style: "o", label: "centre of the turn");
AxisEqual(); XLim(0, 4); YLim(0, 3); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Add a coordinate equal to 1: translations become matrices.

$$\begin{bmatrix}x'\\y'\\1\end{bmatrix} = T_{c}\,R_\theta\,T_{-c}\begin{bmatrix}x\\y\\1\end{bmatrix} \tag{1}$$

Read from the right: bring the centre to the origin, turn, put it back.

## Compute

```ndsharp
Console.WriteLine("M =\n" + Show(M));
Console.WriteLine($"(3, 1) goes to {Show(Multiply(M, new double[] { 3, 1, 1 })[..2], "0.##")}");
```

```text
M =
[ 0  -1   3 ]
[ 1   0  -1 ]
[ 0   0   1 ]
(3, 1) goes to [2 2]
```

## Check

```ndsharp
var p1 = Multiply(M, new double[] { 3, 1, 1 });
var c = Multiply(M, new double[] { 2, 1, 1 });
Check(Abs(p1[0] - 2) < 1e-9 && Abs(p1[1] - 2) < 1e-9 && Abs(c[0] - 2) < 1e-9 && Abs(c[1] - 1) < 1e-9, "centre fixed");
Console.WriteLine("one matrix for the whole movement");
```

```text
one matrix for the whole movement
```

### Answer

By composing three matrices: translate to the origin, rotate, translate back.

## Limits

Bending a shape is not linear: it is approximated by many small pieces, each with its own matrix.
