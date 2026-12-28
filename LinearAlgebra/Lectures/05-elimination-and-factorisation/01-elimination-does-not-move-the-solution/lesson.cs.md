# 5.1 Elimination does not move the solution

**Question.** We replace the equation $x + y = 5$ by itself minus half of $2x - y = 1$. The line changes. Does the solution?

**You need:** 4.1. **You get:** why elimination is allowed.

## The picture

```ndsharp
double[] t = Linspace(-1, 5);

NewFigure();
Plot(t, t.Map(x => 2 * x - 1), Blue, 2.5, label: "2x - y = 1");
foreach (var k in new[] { 0.0, -0.2, -0.35 })
    Plot(t, t.Map(x => (5 + k * 1 - (1 + k * 2) * x) / (1 - k)), "#cccccc", 1);
Plot(t, t.Map(x => 5 - x), Orange, 1.5, label: "x + y = 5");
Plot(t, t.Map(x => 3.0), Green, 2.5, label: "1.5 y = 4.5");
Plot([2], [3], Black, style: "o", markerSize: 9);
Grid(); XLim(-1, 5); YLim(-1, 7); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Adding a multiple of the blue equation to the orange one swings the orange line **around the common point**. When the $x$ has gone, the line is horizontal and shows $y$ at once.

## Equations

If $(x, y)$ satisfies both $E_1$ and $E_2$, it satisfies $E_2 + k E_1$. And we can go back, by subtracting $k E_1$. So

$$\{E_1, E_2\} \quad\text{and}\quad \{E_1,\; E_2 + kE_1\} \tag{1}$$

have **the same solutions**. With $k = -\tfrac12$:

$$\tfrac32\, y = \tfrac92 \tag{2}$$

## Compute

```ndsharp
double[] e1 = [2, -1, 1], e2 = [1, 1, 5];
double k = -e2[0] / e1[0];
var e3 = e2.Map(e1, (a, b) => a + k * b);
Console.WriteLine($"k = {k}, new equation: {Show(e3, "0.##")}");
double y = e3[2] / e3[1], x = (e1[2] - e1[1] * y) / e1[0];
Console.WriteLine($"y = {y}, x = {x}");
```

```text
k = -0.5, new equation: [0 1.5 4.5]
y = 3, x = 2
```

## Check

```ndsharp
Check(x == 2 && y == 3, "(2, 3)");
var again = e3.Map(e1, (a, b) => a - k * b);
Console.WriteLine("back again: " + Show(again, "0.##"));
Check(again.SequenceEqual(e2), "the step is reversible");
```

```text
back again: [1 1 5]
```

### Answer

No: the solution stays $(2, 3)$.

## Limits

Multiplying an equation by zero is not reversible and can add solutions. Every step of elimination must be one that can be undone.

## Exercises

1. Name the three reversible steps.
2. Does the column picture stay the same too?

### Solutions

1. Add a multiple of one equation to another, exchange two, multiply one by a non-zero number.
2. No: the columns and $b$ change. Their weights do not.

## Summary

- Elimination replaces equations by equivalent ones.
- Geometrically, lines and planes swing around the solution.
