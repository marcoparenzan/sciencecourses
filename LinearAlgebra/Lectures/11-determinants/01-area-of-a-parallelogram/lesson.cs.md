# 11.1 Area of a parallelogram

**Question.** By what factor does $\begin{bmatrix}3&1\\1&2\end{bmatrix}$ enlarge areas?

**You need:** 2.1, 1.8. **You get:** the determinant as an area.

## The picture

```ndsharp
double[,] A = Matrix([3, 1], [1, 2]);
NewFigure();
Polygon([0, 1, 1, 0], [0, 0, 1, 1], Gray, 0.6, "unit square");
Polygon([0, 3, 4, 1], [0, 1, 3, 2], Blue, 0.3, "its image");
Arrow(Column(A, 0), Blue); Arrow(Column(A, 1), Orange);
Grid(); AxisEqual(); XLim(-0.5, 5); YLim(-0.5, 4); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The unit square becomes the parallelogram on the columns. Its signed area is the **determinant**:

$$\det\begin{bmatrix}a&b\\c&d\end{bmatrix} = ad - bc \tag{1}$$

Every region is made of small squares, so **every area** is multiplied by the same factor.

## Compute

```ndsharp
Console.WriteLine($"det = {Det(A):0.##}");
double[] t = Linspace(0, 2 * PI, 2001);
double[] x = t.Map(s => 3 * Cos(s) + Sin(s)), y = t.Map(s => Cos(s) + 2 * Sin(s));
double area = 0;
for (int i = 0; i + 1 < t.Length; i++) area += x[i] * y[i + 1] - x[i + 1] * y[i];
area /= 2;
Console.WriteLine($"image of the unit disc: {area:0.####}, that is {area / PI:0.####} times pi");
```

```text
det = 5
image of the unit disc: 15.7079, that is 5 times pi
```

## Check

```ndsharp
double base1 = Norm(Column(A, 0));
double height = Abs(Column(A, 1)[0] * (-1) + Column(A, 1)[1] * 3) / base1;
Console.WriteLine($"base {base1:0.####} times height {height:0.####} = {base1 * height:0.####}");
Check(Abs(base1 * height - 5) < 1e-12 && Abs(Det(A) - 5) < 1e-12 && Abs(area / PI - 5) < 1e-4, "5");
```

```text
base 3.1623 times height 1.5811 = 5
```

### Answer

By 5.

## Limits

The determinant measures area or volume, not length: a matrix can keep areas and stretch enormously in one direction.

## Exercises

1. What is the area factor of a shear?
2. Of $2I$ in the plane?

### Solutions

1. 1.
2. 4.

## Summary

- $\lvert\det A\rvert$ is the factor on areas and volumes.
