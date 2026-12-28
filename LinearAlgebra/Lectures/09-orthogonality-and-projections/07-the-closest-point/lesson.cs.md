# 9.7 The closest point is found at right angles

**Question.** How far is $(1,2,6)$ from the plane $z = x + y$?

**You need:** 9.4, 1.6. **You get:** why the projection is the minimum, by Pythagoras.

## The picture

```ndsharp
double[] b = [1, 2, 6], p = [2, 3, 5], q = [0, 3, 3];
NewFigure(7, 6);
Space(6, 15, -5);
Plane(1, 1, -1, 0, Gray, 0.35);
Point3(b, Black, 60); Point3(p, Green, 60); Point3(q, Orange, 60);
Plot3([b[0], p[0], q[0], b[0]], [b[1], p[1], q[1], b[1]], [b[2], p[2], q[2], b[2]], Black, 1.5);
Text3(b, " b"); Text3(p, " p"); Text3(q, " q");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

$b$, its projection $p$ and any other point $q$ of the plane make a right triangle.

## Equations

$$\lVert b - q\rVert^2 = \lVert b - p\rVert^2 + \lVert p - q\rVert^2 \tag{1}$$

because $b - p$ is normal to the plane and $p - q$ lies in it. So $\lVert b - q\rVert$ is smallest when $q = p$. From the normal $n$:

$$\text{distance} = \frac{\lvert n\cdot b - d\rvert}{\lVert n\rVert} \tag{2}$$

## Compute

```ndsharp
double[] n = [1, 1, -1];
double distance = Abs(Dot(n, b)) / Norm(n);
Console.WriteLine($"distance = {distance:0.####}");
double S(double[] a, double[] c) => Dot(a.Map(c, (x, y) => x - y), a.Map(c, (x, y) => x - y));
Console.WriteLine($"{S(b, q)} = {S(b, p)} + {S(p, q)}");
```

```text
distance = 1.7321
11 = 3 + 8
```

## Check

```ndsharp
Check(S(b, q) == S(b, p) + S(p, q), "Pythagoras");
Check(Abs(distance - Sqrt(3)) < 1e-12 && Abs(distance - Sqrt(S(b, p))) < 1e-12, "sqrt 3");
Console.WriteLine("the two formulas agree");
```

```text
the two formulas agree
```

### Answer

$\sqrt3 \approx 1.732$.

## Limits

This holds for the Euclidean length. In other norms the closest point need not be at a right angle, nor unique.

## Exercises

1. How far is the origin from $x+y+z = 3$?
2. What is the closest point?

### Solutions

1. $\sqrt3$.
2. $(1,1,1)$.

## Summary

- Right angle ⇒ shortest, by Pythagoras.
