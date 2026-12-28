# 10.1 Why orthonormal coordinates are free

**Question.** What are the coordinates of $(5,10)$ in the basis $(0.6, 0.8)$, $(-0.8, 0.6)$?

**You need:** 8.4, 9.3. **You get:** coordinates without solving a system.

## The picture

```ndsharp
double[] q1 = [0.6, 0.8], q2 = [-0.8, 0.6], v = [5, 10];
double c1 = Dot(q1, v), c2 = Dot(q2, v);
NewFigure();
TransformedGrid(FromColumns(q1, q2), extent: 12, color: "#dddddd");
Arrow(c1 * q1[0], c1 * q1[1], Blue, label: "c1 q1");
Arrow(c2 * q2[0], c2 * q2[1], Orange, x0: c1 * q1[0], y0: c1 * q1[1], label: "c2 q2");
Arrow(v, Black, label: "v");
AxisEqual(); XLim(-3, 10); YLim(-1, 12); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The basis is **orthonormal** when $q_i \cdot q_j$ is 1 for $i = j$ and 0 otherwise. Taking the product of $v = \sum c_i q_i$ with $q_j$:

$$c_j = q_j \cdot v, \qquad v = \sum_j (q_j\cdot v)\,q_j \tag{1}$$

and the length is read from the coordinates: $\lVert v\rVert^2 = \sum c_j^2$.

## Compute

```ndsharp
Console.WriteLine($"c1 = {c1:0.####}, c2 = {c2:0.####}");
Console.WriteLine($"|v|^2 = {Dot(v, v):0.####}, c1^2 + c2^2 = {c1 * c1 + c2 * c2:0.####}");
```

```text
c1 = 11, c2 = 2
|v|^2 = 125, c1^2 + c2^2 = 125
```

## Check

```ndsharp
var solved = Solve(FromColumns(q1, q2), v);
Console.WriteLine("by solving the system: " + Show(solved, "0.####"));
Check(Abs(c1 - 11) < 1e-12 && Abs(c2 - 2) < 1e-12, "(11, 2)");
Check(Norm(solved.Map(new[] { c1, c2 }, (a, b) => a - b)) < 1e-12, "same");
```

```text
by solving the system: [11 2]
```

### Answer

$(11, 2)$: two dot products.

## Limits

The shortcut (1) is **wrong** for a basis that is not orthonormal (8.4).

## Exercises

1. What if the basis is orthogonal but not of length 1?
2. Coordinates of $q_1$?

### Solutions

1. $c_j = q_j\cdot v / q_j\cdot q_j$.
2. $(1, 0)$.

## Summary

- Orthonormal: coordinates are dot products.
- Lengths are preserved.
