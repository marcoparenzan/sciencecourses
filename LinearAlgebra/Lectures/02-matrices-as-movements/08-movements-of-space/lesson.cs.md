# 2.8 Movements of 3D space

**Question.** A box corner is at $(1, 0, 1)$. We turn the box by $90°$ about the vertical axis. Where is the corner, and would two turns about different axes give the same result in either order?

**You need:** 2.4, 2.7. **You get:** 3×3 matrices read by columns, and rotations in space.

## The picture

```ndsharp
double[,] Rz(double d) => Matrix([Cos(Radians(d)), -Sin(Radians(d)), 0], [Sin(Radians(d)), Cos(Radians(d)), 0], [0, 0, 1]);
double[,] Rx(double d) => Matrix([1, 0, 0], [0, Cos(Radians(d)), -Sin(Radians(d))], [0, Sin(Radians(d)), Cos(Radians(d))]);

void Frame(double[,] M)
{
    Space(1.1, 22, -55);
    string[] colors = [Blue, Orange, Green];
    for (int j = 0; j < 3; j++) Arrow3(Column(M, j), colors[j]);
    var corner = Multiply(M, [1, 0, 1]);
    Arrow3(corner, Black);
}

NewFigure(12, 4.5);
Subplot(1, 3, 1); Frame(Identity(3)); Title("start");
Subplot(1, 3, 2); Frame(Rz(90)); Title("turn about z");
Subplot(1, 3, 3); Frame(Multiply(Rx(90), Rz(90))); Title("then about x");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Blue, orange, green: the images of $e_1, e_2, e_3$. Black: the corner.

## Equations

A turn about the $z$ axis leaves $e_3$ alone and turns the other two as in the plane:

$$R_z(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad R_x(\theta) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{bmatrix} \tag{1}$$

## Compute

```ndsharp
double[] corner = [1, 0, 1];
Console.WriteLine("after Rz(90):        " + Show(Multiply(Rz(90), corner), "0.##"));
var zThenX = Multiply(Rx(90), Multiply(Rz(90), corner));
var xThenZ = Multiply(Rz(90), Multiply(Rx(90), corner));
Console.WriteLine("z first, then x:     " + Show(zThenX, "0.##"));
Console.WriteLine("x first, then z:     " + Show(xThenZ, "0.##"));
```

```text
after Rz(90):        [0 1 1]
z first, then x:     [0 -1 1]
x first, then z:     [1 1 0]
```

## Check

A rotation keeps lengths and has determinant $+1$:

```ndsharp
var M = Multiply(Rx(90), Rz(90));
Console.WriteLine($"length {Norm(zThenX):0.####} (was {Norm(corner):0.####}), det {Det(M):0.####}");
Check(Norm(Multiply(Rz(90), corner).Map(new double[] { 0, 1, 1 }, (a, b) => a - b)) < 1e-12, "(0, 1, 1)");
Check(Norm(zThenX.Map(xThenZ, (a, b) => a - b)) > 0.5, "the order matters");
```

```text
length 1.4142 (was 1.4142), det 1
```

### Answer

After the turn about $z$ the corner is at $(0, 1, 1)$. No: turning about $z$ then $x$ and about $x$ then $z$ end in different places.

## Limits

These are turns about the coordinate axes. A turn about any axis is built in 15.10.

## Exercises

1. Write the mirror on the plane $z = 0$.
2. What is its determinant?

### Solutions

1. $\operatorname{diag}(1, 1, -1)$.
2. $-1$: orientation is reversed.

## Summary

- The three columns are the images of $e_1, e_2, e_3$.
- A rotation has one direction that stays: its axis.
- Rotations in space do not commute.
