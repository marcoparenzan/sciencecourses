# 1.4 Length and distance

**Question.** How far is it from $(1, 2)$ to $(7, 10)$, in a straight line and along streets that run east and north?

**You need:** Pythagoras' theorem, 1.2. **You get:** the norm of a vector, and that there is more than one.

## The picture

```ndsharp
double[] p = [1, 2], q = [7, 10];
double[] d = q.Map(p, (a, b) => a - b);

NewFigure();
Arrow(d[0], d[1], Black, x0: p[0], y0: p[1], label: "q - p");
Plot([p[0], q[0], q[0]], [p[1], p[1], q[1]], Orange, 2, label: "along the streets");
Plot([p[0], q[0]], [p[1], q[1]], Gray, style: "o");
Grid(); AxisEqual(); XLim(0, 9); YLim(1, 11); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The length, or **norm**, of $v$ is the hypotenuse of its components:

$$\lVert v \rVert = \sqrt{v_1^2 + v_2^2} \tag{1}$$

The distance of two points is $\lVert q - p \rVert$. Scaling scales the length, $\lVert t v \rVert = \lvert t \rvert\,\lVert v \rVert$, and $v / \lVert v \rVert$ has length 1: a **unit vector**, pure direction.

Along the streets we add the absolute values instead:

$$\lVert v \rVert_1 = \lvert v_1\rvert + \lvert v_2 \rvert \tag{2}$$

## Compute

```ndsharp
double straight = Norm(d);
double streets = d.Sum(x => Abs(x));
double[] unit = d.Map(x => x / straight);
Console.WriteLine($"straight {straight:0.##}, streets {streets:0.##}");
Console.WriteLine("unit vector " + Show(unit, "0.##"));
```

```text
straight 10, streets 14
unit vector [0.6 0.8]
```

The points at distance 1 from the origin depend on the norm:

```ndsharp
double[] t = Linspace(0, 2 * PI, 400);
NewFigure();
Plot(t.Map(Cos), t.Map(Sin), Blue, 2, label: "straight");
Plot([1, 0, -1, 0, 1], [0, 1, 0, -1, 0], Orange, 2, label: "streets");
Plot([1, -1, -1, 1, 1], [1, 1, -1, -1, 1], Green, 2, label: "largest component");
Grid(); AxisEqual(); XLim(-1.5, 2.8); YLim(-1.5, 1.5); Legend("upper right"); Title("three unit circles");
ShowFigure();
```

![Figure 2](lesson.cs_images/cell-006-1.png)

## Check

```ndsharp
Check(Abs(Norm(unit) - 1) < 1e-12, "unit length");
Check(straight <= streets, "the straight line is the shortest");
Console.WriteLine(Show(unit.Map(x => x * straight), "0.##"));
```

```text
[6 8]
```

### Answer

10 in a straight line, 14 along the streets.

## Limits

Lengths need the same unit on both axes. A "distance" between a list of an age in years and an income in euro has no meaning until the units are chosen (22.2).

## Exercises

1. What is the length of $(2, -3, 6)$?
2. Give the unit vector along $(0, -5)$.

### Solutions

1. $\sqrt{4 + 9 + 36} = 7$.
2. $(0, -1)$.

## Summary

- The norm is the length of the arrow; distance is the norm of the difference.
- Dividing by the norm leaves the direction.
- Other norms measure length in other ways and draw other unit circles.
