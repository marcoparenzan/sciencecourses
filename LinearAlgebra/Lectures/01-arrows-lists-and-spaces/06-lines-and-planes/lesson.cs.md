# 1.6 Lines and planes through the origin, and away from it

**Question.** How far from the origin is the plane $x + 2y + 2z = 6$, and which of its points is the closest?

**You need:** 1.3, 1.5. **You get:** the two descriptions of lines and planes: by directions and by a normal.

## The picture

```ndsharp
double[] n = [1, 2, 2];
double d = 6;
double[] closest = n.Map(x => d / Dot(n, n) * x);

NewFigure(7, 6);
Space(4, 20, 25);
Planes([[1, 2, 2, 0], [1, 2, 2, 6]], [Gray, Blue]);
Arrow3(closest, Black, label: "to the closest point");
Point3(closest, Black);
XLabel("x"); YLabel("y"); ZLabel("z"); Title("grey: through the origin; blue: away from it");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**By directions** (a start and the arrows we may follow):

$$\text{line: } p + t\,u, \qquad \text{plane: } p + s\,u + t\,w \tag{1}$$

**By a normal** $n$ (the arrow at right angles):

$$n \cdot x = d \tag{2}$$

With $d = 0$ the set contains the origin; otherwise it is the same set, shifted. The closest point to the origin lies along $n$, at $x = c\,n$; putting it in (2) gives $c = d / (n\cdot n)$, so the distance is

$$\text{distance} = \frac{\lvert d \rvert}{\lVert n \rVert} \tag{3}$$

## Compute

```ndsharp
Console.WriteLine("closest point: " + Show(closest, "0.####"));
Console.WriteLine($"distance: {Abs(d) / Norm(n):0.####}");
```

```text
closest point: [0.6667 1.3333 1.3333]
distance: 2
```

The same plane by directions: two arrows at right angles to $n$.

```ndsharp
double[] u = [2, -1, 0], w = [2, 0, -1];
Console.WriteLine($"n.u = {Dot(n, u)}, n.w = {Dot(n, w)}");
for (int s = -1; s <= 1; s++)
{
    var x = closest.Map(u, (c, v) => c + s * v).Map(w, (c, v) => c + 2 * v);
    Console.WriteLine($"{Show(x, "0.###")}  n.x = {Dot(n, x):0.###}");
    Check(Abs(Dot(n, x) - d) < 1e-9, "the point is on the plane");
}
```

```text
n.u = 0, n.w = 0
[2.667 2.333 -0.667]  n.x = 6
[4.667 1.333 -0.667]  n.x = 6
[6.667 0.333 -0.667]  n.x = 6
```

## Check

No other point of the plane is nearer:

```ndsharp
Seed(1);
double best = double.MaxValue;
for (int i = 0; i < 1000; i++)
{
    double s = 4 * Rand() - 2, t = 4 * Rand() - 2;
    var x = closest.Map(u, (c, v) => c + s * v).Map(w, (c, v) => c + t * v);
    best = Min(best, Norm(x));
}
Console.WriteLine($"smallest of 1000 random points: {best:0.####}");
Check(best >= Norm(closest) - 1e-12, "no point is closer");
```

```text
smallest of 1000 random points: 2.0011
```

### Answer

The distance is 2, at the point $(2/3, 4/3, 4/3)$.

## Limits

In space one equation gives a plane, not a line: a line needs two equations (4.3), or a point and a direction.

## Exercises

1. Write the line through $(1, 1)$ with direction $(2, 1)$ as one equation.
2. How far from the origin is $3x + 4y = 10$?

### Solutions

1. The normal is $(1, -2)$: $x - 2y = -1$.
2. $10/5 = 2$.

## Summary

- Directions build a set; a normal tests membership.
- Through the origin: $d = 0$.
- The distance from the origin is $\lvert d\rvert / \lVert n\rVert$.
