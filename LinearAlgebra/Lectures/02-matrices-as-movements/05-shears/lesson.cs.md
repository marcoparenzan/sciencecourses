# 2.5 Shears

**Question.** To make an italic letter, a program slides each point to the right by a quarter of its height. Where does the point $(0, 4)$ go, and does the letter get bigger?

**You need:** 2.1. **You get:** the movement that slides layers, the heart of elimination (5.2).

## The picture

```ndsharp
double[] hx = [0, 0.6, 0.6, 2, 2, 2.6, 2.6, 2, 2, 0.6, 0.6, 0];
double[] hy = [0, 0, 1.7, 1.7, 0, 0, 4, 4, 2.3, 2.3, 4, 4];
double[,] S = Matrix([1, 0.25], [0, 1]);
double[] sx = hx.Map(hy, (a, b) => S[0, 0] * a + S[0, 1] * b);
double[] sy = hx.Map(hy, (a, b) => S[1, 0] * a + S[1, 1] * b);

NewFigure();
Polygon(hx, hy, Gray, 0.4, "upright");
Polygon(sx, sy, Blue, 0.5, "italic");
Arrow(1, 0, Black, x0: 0, y0: 4);
AxisEqual(); Grid(); XLim(-1, 5); YLim(-0.5, 4.8); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The bottom stays; the higher a point, the further it slides. Think of a deck of cards pushed sideways.

## Equations

$$S = \begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}, \qquad S\begin{bmatrix}x\\y\end{bmatrix} = \begin{bmatrix} x + k y \\ y \end{bmatrix} \tag{1}$$

Every horizontal layer moves as a whole, so **areas do not change**. The shear is undone by the opposite one:

$$\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} 1 & -k \\ 0 & 1 \end{bmatrix} \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("(0, 4) goes to " + Show(Multiply(S, [0, 4]), "0.##"));

double Area(double[] x, double[] y)
{
    double s = 0;
    for (int i = 0; i < x.Length; i++) { int k = (i + 1) % x.Length; s += x[i] * y[k] - x[k] * y[i]; }
    return s / 2;
}
Console.WriteLine($"area before {Area(hx, hy):0.####}, after {Area(sx, sy):0.####}");
```

```text
(0, 4) goes to [1 4]
area before 5.64, after 5.64
```

## Check

```ndsharp
var back = Matrix([1, -0.25], [0, 1]);
Console.WriteLine(Show(Multiply(back, S)));
Console.WriteLine($"det = {Det(S)}");
Check(Abs(Area(hx, hy) - Area(sx, sy)) < 1e-12, "areas agree");
```

```text
[ 1  0 ]
[ 0  1 ]
det = 1
```

### Answer

To $(1, 4)$. The letter leans but its area is the same.

## Limits

A shear keeps area but not lengths or angles: the upright strokes of the letter become longer than before.

## Exercises

1. Write the shear that slides upwards by twice the distance from the $y$ axis.
2. Where does $(1, 1)$ go under it?

### Solutions

1. $\begin{bmatrix}1&0\\2&1\end{bmatrix}$.
2. $(1, 3)$.

## Summary

- A shear slides parallel layers in proportion to their distance from a fixed line.
- Area and orientation are kept.
- Its inverse slides back.
