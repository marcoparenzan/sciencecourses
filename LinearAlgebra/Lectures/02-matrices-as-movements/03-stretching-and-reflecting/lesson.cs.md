# 2.3 Stretching and reflecting

**Question.** A mirror lies along the line $y = x/2$. Where is the image of the point $(5, 0)$?

**You need:** 2.1. **You get:** the matrices of stretches and mirrors, and what orientation is.

## The picture

```ndsharp
double[] fx = [0, 1, 1, 0.4, 0.4, 0.8, 0.8, 0.4, 0.4, 0];
double[] fy = [0, 0, 0.3, 0.3, 0.7, 0.7, 1, 1, 1.6, 1.6];
void Shape(double[,] M, string color)
{
    var x = fx.Map(fy, (a, b) => M[0, 0] * a + M[0, 1] * b);
    var y = fx.Map(fy, (a, b) => M[1, 0] * a + M[1, 1] * b);
    Polygon(x, y, color, 0.5);
}

double[,] stretch = Matrix([2, 0], [0, 0.5]);
double[,] swap = Matrix([0, 1], [1, 0]);

NewFigure(9, 4.5);
Subplot(1, 2, 1); Shape(Identity(2), Gray); Shape(stretch, Blue); AxisEqual(); Grid(); Title("stretch");
Subplot(1, 2, 2); Shape(Identity(2), Gray); Shape(swap, Orange); Plot([-0.2, 2], [-0.2, 2], Black, 1, "--"); AxisEqual(); Grid(); Title("mirror on y = x");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The grey letter is before, the coloured one after. The mirrored letter cannot be turned back into the grey one by sliding and rotating it in the plane: its **orientation** has changed.

## Equations

A stretch by $s$ along $x$ and $t$ along $y$:

$$\begin{bmatrix} s & 0 \\ 0 & t \end{bmatrix} \tag{1}$$

A mirror on the line at angle $\theta$ keeps the direction $u = (\cos\theta, \sin\theta)$ and reverses the one at right angles. Following the two basis arrows gives

$$R_\theta = \begin{bmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{bmatrix} \tag{2}$$

## Compute

```ndsharp
double theta = Atan(0.5);
double[,] mirror = Matrix([Cos(2 * theta), Sin(2 * theta)], [Sin(2 * theta), -Cos(2 * theta)]);
double[] p = [5, 0];
double[] image = Multiply(mirror, p);
Console.WriteLine(Show(mirror));
Console.WriteLine("image of (5, 0): " + Show(image, "0.####"));

NewFigure();
Plot([-2, 6], [-1, 3], Black, 1, "--", label: "mirror");
Arrow(p, Gray, label: "(5, 0)");
Arrow(image, Blue, label: "image");
Plot([p[0], image[0]], [p[1], image[1]], Gray, 1, ":");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
image of (5, 0): [3 4]
```

![Figure 2](lesson.cs_images/cell-004-1.png)

## Check

A mirror keeps lengths, leaves its own line alone, and done twice gives the start:

```ndsharp
Console.WriteLine($"lengths {Norm(p)} and {Norm(image):0.####}");
Console.WriteLine("on the mirror: " + Show(Multiply(mirror, [2, 1]), "0.####"));
Console.WriteLine(Show(Multiply(mirror, mirror)));
Check(Abs(image[0] - 3) < 1e-12 && Abs(image[1] - 4) < 1e-12, "(3, 4)");
Console.WriteLine($"determinants: stretch {Det(stretch):0.##}, mirror {Det(mirror):0.##}");
```

```text
lengths 5 and 5
on the mirror: [2 1]
[ 1  0 ]
[ 0  1 ]
determinants: stretch 1, mirror -1
```

### Answer

At $(3, 4)$.

## Limits

This mirror passes through the origin. A mirror elsewhere moves the origin and needs the construction of 2.9.

## Exercises

1. Which matrix mirrors on the $x$ axis?
2. What does $\begin{bmatrix}-1&0\\0&-1\end{bmatrix}$ do? Is it a mirror?

### Solutions

1. $\begin{bmatrix}1&0\\0&-1\end{bmatrix}$, formula (2) with $\theta = 0$.
2. A half turn. It keeps orientation, so it is not a mirror.

## Summary

- A diagonal matrix stretches along the axes.
- A mirror keeps one direction and reverses the perpendicular one.
- Mirrors flip orientation; the determinant says so with a minus sign (11.2).
