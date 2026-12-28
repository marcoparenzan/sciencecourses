# 8.11 Change of basis for polynomials

**Question.** Write $p(x) = 2 - 3x + x^2$ in powers of $(x - 1)$.

**You need:** 6.7 for the idea that polynomials are vectors, 8.2. **You get:** change of basis where the vectors are not arrows.

## The picture

```ndsharp
double[] x = Linspace(-0.5, 3, 200);
NewFigure(9, 4.2);
Subplot(1, 2, 1);
Plot(x, x.Map(t => 1.0), Blue, label: "1"); Plot(x, x, Orange, label: "x"); Plot(x, x.Map(t => t * t), Green, label: "x^2");
Grid(); Legend("upper left"); Title("first basis");
Subplot(1, 2, 2);
Plot(x, x.Map(t => 1.0), Blue, label: "1"); Plot(x, x.Map(t => t - 1), Orange, label: "x - 1"); Plot(x, x.Map(t => (t - 1) * (t - 1)), Green, label: "(x - 1)^2");
Grid(); Legend("upper left"); Title("second basis");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The "arrows" of these bases are functions.

## Equations

The polynomials of degree at most 2 form a space of dimension 3. In the basis $1, x, x^2$ our $p$ has coordinates $(2, -3, 1)$. The columns of $P$ are the new basis written in the old one:

$$1 = (1,0,0), \quad x - 1 = (-1, 1, 0), \quad (x-1)^2 = (1, -2, 1) \tag{1}$$

The new coordinates are $P^{-1}(2,-3,1)$.

## Compute

```ndsharp
double[,] P = FromColumns([1, 0, 0], [-1, 1, 0], [1, -2, 1]);
double[] old = [2, -3, 1];
double[] c = Solve(P, old);
Console.WriteLine("P =\n" + Show(P));
Console.WriteLine("coordinates in powers of (x - 1): " + Show(c, "0.##"));
```

```text
P =
[ 1  -1   1 ]
[ 0   1  -2 ]
[ 0   0   1 ]
coordinates in powers of (x - 1): [0 -1 1]
```

## Check

The two expressions must agree at every $x$:

```ndsharp
var first = x.Map(t => old[0] + old[1] * t + old[2] * t * t);
var second = x.Map(t => c[0] + c[1] * (t - 1) + c[2] * (t - 1) * (t - 1));
double gap = first.Map(second, (a, b) => Abs(a - b)).Max();
Console.WriteLine($"largest difference: {gap:0.##E+0}");
Check(gap < 1e-12, "same polynomial");
Check(Norm(c.Map(new double[] { 0, -1, 1 }, (a, b) => a - b)) < 1e-12, "(0, -1, 1)");
```

```text
largest difference: 1.33E-15
```

### Answer

$p(x) = -(x-1) + (x-1)^2$.

## Limits

The powers $1, x, x^2, \dots$ of high degree look alike on an interval: a poor basis for computing. Orthogonal polynomials are much better (10.9).

## Exercises

1. Why is the first coordinate zero?
2. What are the coordinates of $x^2$ in the second basis?

### Solutions

1. Because $p(1) = 0$.
2. $x^2 = 1 + 2(x-1) + (x-1)^2$: $(1, 2, 1)$.

## Summary

- Polynomials are vectors; a basis gives them coordinates.
- The same $P^{-1}$ rule changes them.
