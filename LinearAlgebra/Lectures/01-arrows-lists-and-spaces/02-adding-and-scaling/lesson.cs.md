# 1.2 Adding arrows and scaling them

**Question.** A boat moves $(3, 1)$ km per hour through the water, and the water moves $(1, 2)$. Where is the boat after one hour, and after half an hour?

**You need:** 1.1. **You get:** the two operations on which all of linear algebra is built.

## The picture

```ndsharp
double[] a = [3, 1], b = [1, 2];
double[] sum = a.Map(b, (x, y) => x + y);

NewFigure();
Arrow(a, Blue, label: "a: the boat");
Arrow(b[0], b[1], Orange, x0: a[0], y0: a[1], label: "then b: the water");
Arrow(b, Orange, width: 1);
Arrow(a[0], a[1], Blue, x0: b[0], y0: b[1], width: 1);
Arrow(sum, Black, label: "a + b");
Grid(); AxisEqual(); XLim(-1, 6); YLim(-1, 4); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

Head to tail, in either order, we arrive at the same place: the two paths are the sides of a parallelogram.

## Equations

$$a + b = \begin{bmatrix} a_1 + b_1 \\ a_2 + b_2 \end{bmatrix}, \qquad t\,a = \begin{bmatrix} t a_1 \\ t a_2 \end{bmatrix} \tag{1}$$

The number $t$ is a **scalar**: it stretches ($t > 1$), shrinks ($0 < t < 1$) or reverses ($t < 0$) the arrow. Subtraction is $a - b = a + (-1)\,b$.

## Compute

```ndsharp
double[] half = sum.Map(x => 0.5 * x);
Console.WriteLine("after 1 h:   " + Show(sum, "0.##"));
Console.WriteLine("after 1/2 h: " + Show(half, "0.##"));

NewFigure();
foreach (var t in new[] { 2.0, 1.0, 0.5, -1.0 })
    Arrow(t * sum[0], t * sum[1], t < 0 ? Orange : Blue, width: t == 1 ? 3 : 1);
Plot([2 * sum[0], -sum[0]], [2 * sum[1], -sum[1]], Gray, 1, "--");
Grid(); AxisEqual(); Title("multiples of a + b lie on one line");
ShowFigure();
```

```text
after 1 h:   [4 3]
after 1/2 h: [2 1.5]
```

![Figure 2](lesson.cs_images/cell-004-1.png)

## Check

Order does not matter, and scaling a sum is summing the scaled arrows:

```ndsharp
Check(a.Map(b, (x, y) => x + y).SequenceEqual(b.Map(a, (x, y) => x + y)), "a + b = b + a");
var left = sum.Map(x => 0.5 * x);
var right = a.Map(b, (x, y) => 0.5 * x + 0.5 * y);
Console.WriteLine(Show(left, "0.##") + " = " + Show(right, "0.##"));
Check(left.SequenceEqual(right), "t (a + b) = t a + t b");
```

```text
[2 1.5] = [2 1.5]
```

### Answer

After one hour at $(4, 3)$, after half an hour at $(2, 1.5)$.

## Limits

Velocities add like this at everyday speeds, not near the speed of light. Some things with a size and a direction do not add at all: rotations of a body in space depend on the order (2.8, 3.4).

## Exercises

1. Compute $2(1, -1) - 3(0, 2)$.
2. Which $b$ gives $(3, 1) + b = (0, 0)$?

### Solutions

1. $(2, -8)$.
2. $(-3, -1)$, the reversed arrow.

## Summary

- Sum: head to tail. Scaling: stretch along the same line.
- All multiples of one arrow fill a line through the origin.
