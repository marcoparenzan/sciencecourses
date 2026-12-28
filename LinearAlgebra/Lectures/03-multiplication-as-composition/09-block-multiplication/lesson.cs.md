# 3.9 Block multiplication

**Question.** Two rigid movements of the plane, each a rotation $R$ and a shift $t$. What are the rotation and the shift of the two in a row?

**You need:** 2.9, 3.2. **You get:** multiplication of matrices made of blocks.

## The picture

```ndsharp
double[,] Rigid(double deg, double tx, double ty) => Matrix(
    [Cos(Radians(deg)), -Sin(Radians(deg)), tx],
    [Sin(Radians(deg)), Cos(Radians(deg)), ty],
    [0, 0, 1]);
double[,] first = Rigid(30, 3, 0), second = Rigid(60, 0, 2);
double[,] both = Multiply(second, first);

double[][] flag = [[0, 0, 1], [0, 1.2, 1], [0.8, 0.9, 1], [0, 0.6, 1]];
void Flag(double[,] M, string color, string label)
{
    var p = flag.Map(v => Multiply(M, v));
    Plot(p.Map(v => v[0]), p.Map(v => v[1]), color, 2, label: label);
}
NewFigure();
Flag(Identity(3), Gray, "start");
Flag(first, Blue, "after the first");
Flag(both, Orange, "after both");
AxisEqual(); Grid(); Legend("upper left"); XLim(-3, 5); YLim(-0.5, 7);
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Matrices cut into blocks of fitting sizes multiply block by block, keeping the order inside each product:

$$\begin{bmatrix}R_2 & t_2\\0 & 1\end{bmatrix}\begin{bmatrix}R_1 & t_1\\0 & 1\end{bmatrix} = \begin{bmatrix}R_2R_1 & R_2t_1 + t_2\\0&1\end{bmatrix} \tag{1}$$

The rotations compose; the first shift is turned by the second rotation before the second shift is added.

## Compute

```ndsharp
double[,] Block(double[,] M) => Matrix([M[0, 0], M[0, 1]], [M[1, 0], M[1, 1]]);
double[] Shift(double[,] M) => [M[0, 2], M[1, 2]];
var R = Multiply(Block(second), Block(first));
var t = Multiply(Block(second), Shift(first)).Map(Shift(second), (a, b) => a + b);
Console.WriteLine("R2 R1 =\n" + Show(R, "0.####"));
Console.WriteLine("R2 t1 + t2 = " + Show(t, "0.####"));
Console.WriteLine("full product:\n" + Show(both, "0.####"));
```

```text
R2 R1 =
[ 0  -1 ]
[ 1   0 ]
R2 t1 + t2 = [1.5 4.5981]
full product:
[ 0  -1     1.5 ]
[ 1   0  4.5981 ]
[ 0   0       1 ]
```

## Check

```ndsharp
Check(Block(both).Cast<double>().Zip(R.Cast<double>(), (p, q) => Abs(p - q)).Max() < 1e-12, "rotation block");
Check(Norm(Shift(both).Map(t, (a, b) => a - b)) < 1e-12, "shift block");
Console.WriteLine("blocks agree");
```

```text
blocks agree
```

### Answer

The rotation is $R_2R_1$ (here $90°$), the shift $R_2t_1 + t_2$.

## Limits

Block sizes must match where they meet, and blocks do not commute even when they are square.

## Exercises

1. What is the square of $\begin{bmatrix}I & B\\0 & I\end{bmatrix}$?
2. What is its inverse?

### Solutions

1. $\begin{bmatrix}I & 2B\\0&I\end{bmatrix}$.
2. $\begin{bmatrix}I & -B\\0&I\end{bmatrix}$.

## Summary

- Blocks multiply like numbers, in order.
- Large structured problems are solved by blocks; computers also use blocks for speed.
