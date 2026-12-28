# 20.3 Why pivoting matters

**Question.** Solve $10^{-20}x + y = 1$, $x + y = 2$ by elimination. What can go wrong?

**You need:** 5.4, 20.1. **You get:** the reason for row exchanges.

## The picture

The two lines cross at a good angle: the problem is well conditioned.

```ndsharp
NewFigure(6, 5);
var x = Linspace(0, 2, 2);
Plot(x, x.Map(v => 1 - 1e-20 * v), Blue, 2, label: "1e-20 x + y = 1");
Plot(x, x.Map(v => 2 - v), Orange, 2, label: "x + y = 2");
AxisEqual(); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Without exchange the multiplier is $10^{20}$, and row 2 becomes $(1 - 10^{20})y = 2 - 10^{20}$. In floating point the 1 and the 2 vanish. **Partial pivoting** takes the largest entry of the column as pivot, so every multiplier is at most 1.

## Compute

```ndsharp
double eps = 1e-20;
double m = 1 / eps;
double y = (2 - m * 1) / (1 - m * 1), xBad = (1 - y) / eps;
Console.WriteLine($"without exchange: x = {xBad}, y = {y}");
var good = Solve(Matrix([eps, 1], [1, 1]), [1, 2]);
Console.WriteLine($"with exchange:    x = {good[0]}, y = {good[1]}");
```

```text
without exchange: x = 0, y = 1
with exchange:    x = 1, y = 1
```

## Check

```ndsharp
Check(xBad == 0 && y == 1, "x completely wrong");
Check(Abs(good[0] - 1) < 1e-12 && Abs(good[1] - 1) < 1e-12, "x = 1, y = 1");
Console.WriteLine("the library pivots");
```

```text
the library pivots
```

### Answer

A tiny pivot wipes out the other equation: $x$ comes out 0 instead of 1.

## Limits

Partial pivoting is very good in practice, but there are contrived matrices where it still grows errors.

## Exercises

1. Largest multiplier with partial pivoting?
2. Do positive definite matrices need exchanges?

### Solutions

1. 1.
2. No.

## Summary

- Small pivots are dangerous; exchange rows.
