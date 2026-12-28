# 1.1 A vector three ways: arrow, list, point

**Question.** A drone flies 3 km east and 4 km north. Is this "a vector" a drawing, a pair of numbers or a place?

**You need:** the Cartesian plane. **You get:** the three readings of a vector, and when each is useful.

## The picture

```ndsharp
double[] v = [3, 4];

NewFigure();
Arrow(v, Blue, label: "from the origin");
Arrow(3, 4, Orange, x0: 2, y0: -1, label: "from (2, -1)");
Arrow(3, 4, Green, x0: -4, y0: 1, label: "from (-4, 1)");
Plot([3], [4], Black, style: "o", label: "the point (3, 4)");
Grid(); AxisEqual(); XLim(-5, 7); YLim(-2, 6); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The three arrows have the same length and direction: they are **the same vector**.

| Reading | What it is | Good for |
|---|---|---|
| arrow | a length and a direction, anywhere | movements, forces, velocities |
| list | $(3, 4)$ | computing |
| point | the tip of the arrow that starts at the origin | pictures of sets: lines, planes |

## Equations

$$v = \begin{bmatrix} 3 \\ 4 \end{bmatrix} \tag{1}$$

The first number is the step to the right, the second the step up. From a start point $p$ the arrow ends at

$$q = p + v \tag{2}$$

so the vector between two points is their difference, $v = q - p$.

## Compute

```ndsharp
double[] start = [2, -1], end = [5, 3];
double[] between = end.Map(start, (q, p) => q - p);
Console.WriteLine("end - start = " + Show(between, "0.##"));
```

```text
end - start = [3 4]
```

## Check

Every one of the three arrows must give the same difference:

```ndsharp
double[][] starts = [[0, 0], [2, -1], [-4, 1]];
foreach (var p in starts)
{
    var q = p.Map(v, (a, b) => a + b);
    var d = q.Map(p, (a, b) => a - b);
    Console.WriteLine($"from {Show(p, "0")} to {Show(q, "0")}: {Show(d, "0")}");
    Check(d.SequenceEqual(v), "same vector");
}
```

```text
from [0 0] to [3 4]: [3 4]
from [2 -1] to [5 3]: [3 4]
from [-4 1] to [-1 5]: [3 4]
```

### Answer

All three. The list $(3, 4)$ describes the arrow "3 east, 4 north"; drawn from the drone's base it also marks the place where the drone arrives.

## Limits

A point and a vector are not the same thing: adding two places (Rome plus Milan) has no meaning, while adding two movements does. The list looks the same, so we have to remember what it stands for. And the numbers depend on the chosen axes (8.1).

## Exercises

1. What vector leads from $(1, 1)$ to $(-2, 5)$?
2. Where does that vector end if it starts at $(4, 0)$?

### Solutions

1. $(-3, 4)$.
2. $(1, 4)$.

## Summary

- A vector is an arrow, a list and, from the origin, a point.
- Arrows with the same length and direction are equal.
- End minus start gives the vector.
