# 21.8 Linear programming: corners of a polytope

**Question.** Maximise $3x + 2y$ with $x + y \le 4$, $x \le 3$, $y \le 3$, $x, y \ge 0$.

**You need:** 4.1, 5.3. **You get:** optimisation over linear constraints.

## The picture

```ndsharp
NewFigure(7, 6);
Polygon([0, 3, 3, 1, 0], [0, 0, 1, 3, 3], Blue, 0.25, "allowed region");
var s = Linspace(-0.5, 4.5, 2);
foreach (var level in new[] { 3, 7, 11 }) Plot(s, s.Map(x => (level - 3 * x) / 2), Gray, style: "--");
Plot([3], [1], Black, style: "o", markerSize: 10, label: "optimum");
XLim(-0.5, 4.5); YLim(-0.5, 4); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\max c^\mathsf{T}x \quad \text{subject to} \quad Ax \le b \tag{1}$$

The allowed set is a polytope. A linear function reaches its maximum at a **corner**, where $n$ constraints are equalities: solve those $n$ equations.

## Compute

```ndsharp
var A = Matrix([1, 1], [1, 0], [0, 1], [-1, 0], [0, -1]);
double[] b = [4, 3, 3, 0, 0];
var corners = new List<double[]>();
for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++)
    {
        var M = Matrix(Row(A, i), Row(A, j));
        if (Abs(Det(M)) < 1e-9) continue;
        var p = Solve(M, [b[i], b[j]]);
        if (Multiply(A, p).Map(b, (l, r) => l <= r + 1e-9).All(ok => ok)) corners.Add(p);
    }
foreach (var p in corners) Console.WriteLine($"corner {Show(p, "0.#")}: value {3 * p[0] + 2 * p[1] + 0.0:0.#}");
```

```text
corner [3 1]: value 11
corner [1 3]: value 9
corner [3 0]: value 9
corner [0 3]: value 6
corner [0 0]: value 0
```

## Check

```ndsharp
var best = corners.MaxBy(p => 3 * p[0] + 2 * p[1]);
Check(Abs(best[0] - 3) < 1e-9 && Abs(best[1] - 1) < 1e-9, "(3, 1)");
Console.WriteLine("value 11");
```

```text
value 11
```

### Answer

At $(3, 1)$, with value 11.

## Limits

Trying all corners grows exponentially; the simplex method walks from corner to better corner.

## Exercises

1. What if the objective is $x + y$?
2. What if no point satisfies all constraints?

### Solutions

1. A whole edge is optimal.
2. The problem is infeasible.

## Summary

- Linear goals over linear limits end at corners.
