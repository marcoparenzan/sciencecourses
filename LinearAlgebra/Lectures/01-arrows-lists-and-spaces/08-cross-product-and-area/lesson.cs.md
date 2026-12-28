# 1.8 The cross product and oriented area

**Question.** What is the area of the parallelogram with sides $a = (1, 2, 0)$ and $b = (0, 1, 2)$, and which way does it face?

**You need:** 1.5, 1.7. **You get:** a product of two vectors of space that is a third vector.

## The picture

```ndsharp
double[] a = [1, 2, 0], b = [0, 1, 2];
double[] Cross(double[] p, double[] q) =>
    [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]];
double[] c = Cross(a, b);

NewFigure(7, 6);
Space(3, 22, -20);
Arrow3(a, Blue, label: "a"); Arrow3(b, Orange, label: "b"); Arrow3(c, Black, label: "a x b");
var ab = a.Map(b, (x, y) => x + y);
Plot3([a[0], ab[0], b[0]], [a[1], ab[1], b[1]], [a[2], ab[2], b[2]], Gray, 1);
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix} \tag{1}$$

It is at right angles to $a$ and to $b$, and its length is the area of the parallelogram:

$$\lVert a \times b \rVert = \lVert a\rVert\,\lVert b\rVert \sin\theta \tag{2}$$

Its direction follows the right hand: fingers from $a$ to $b$, thumb along $a\times b$. Therefore $b \times a = -(a\times b)$.

In the plane only the third component is left, a number with a sign: the **oriented area** $a_1 b_2 - a_2 b_1$.

## Compute

```ndsharp
Console.WriteLine("a x b = " + Show(c, "0"));
Console.WriteLine($"area = {Norm(c):0.####}");
Console.WriteLine("b x a = " + Show(Cross(b, a), "0"));
```

```text
a x b = [4 -2 1]
area = 4.5826
b x a = [-4 2 -1]
```

## Check

Right angles, and the area again from lengths and angle:

```ndsharp
double cos = Dot(a, b) / (Norm(a) * Norm(b));
double area = Norm(a) * Norm(b) * Sqrt(1 - cos * cos);
Console.WriteLine($"a.c = {Dot(a, c)}, b.c = {Dot(b, c)}, area from the angle = {area:0.####}");
Check(Dot(a, c) == 0 && Dot(b, c) == 0 && Abs(area - Norm(c)) < 1e-12, "cross product");
```

```text
a.c = 0, b.c = 0, area from the angle = 4.5826
```

### Answer

The area is $\sqrt{21} \approx 4.583$; the parallelogram faces along $(4, -2, 1)$.

## Limits

A cross product with these properties exists in 3 dimensions (and, in another form, in 7). Area and volume in any dimension come from the determinant (11.1).

## Exercises

1. Compute $(1,0,0)\times(0,1,0)$.
2. What is $a \times a$?

### Solutions

1. $(0, 0, 1)$.
2. Zero: the parallelogram is flat.

## Summary

- $a \times b$ is at right angles to both, with length equal to the area.
- The order gives the orientation.
- In the plane, $a_1 b_2 - a_2 b_1$ is the signed area: it returns as the determinant.
