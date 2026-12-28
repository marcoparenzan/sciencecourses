# 17.8 Norms and the condition number

**Question.** How much can a small error in $b$ grow in the solution of a nearly singular system?

**You need:** 17.1. **You get:** $\sigma_{\max}/\sigma_{\min}$.

## The picture

Two almost parallel lines: a tiny shift moves the crossing far.

```ndsharp
NewFigure(7, 5);
var x = Linspace(-1, 3, 2);
Plot(x, x.Map(v => 2 - v), Blue, label: "x + y = 2");
Plot(x, x.Map(v => (2 - v) / 1.05), Orange, label: "x + 1.05 y = 2");
Plot(x, x.Map(v => (2.1 - v) / 1.05), Orange, style: "--", label: "x + 1.05 y = 2.1");
Grid(); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$\|A\| = \sigma_{\max}$ is the largest stretch. The **condition number** is

$$\kappa(A) = \sigma_{\max}/\sigma_{\min} \tag{1}$$

and relative errors obey $\dfrac{|\delta x|}{|x|} \le \kappa\,\dfrac{|\delta b|}{|b|}$.

## Compute

```ndsharp
double[,] A = Matrix([1, 1], [1, 1.05]);
var S = Svd(A).S;
var x1 = Solve(A, [2, 2]); var x2 = Solve(A, [2, 2.1]);
Console.WriteLine($"condition number {S[0] / S[1]:0.#}");
Console.WriteLine($"x for b = (2, 2):   {Show(x1, "0.###")}");
Console.WriteLine($"x for b = (2, 2.1): {Show(x2, "0.###")}");
```

```text
condition number 82
x for b = (2, 2):   [2 0]
x for b = (2, 2.1): [0 2]
```

## Check

```ndsharp
double grow = Norm(x2.Map(x1, (a, b) => a - b)) / Norm(x1) / (0.1 / Norm([2, 2]));
Console.WriteLine($"the error grew {grow:0.#} times");
Check(grow <= S[0] / S[1] + 1e-9 && grow > 20, "bounded by kappa, and large");
```

```text
the error grew 40 times
```

### Answer

Up to $\kappa \approx 82$ times here; a change of 5 % in one equation moves the solution from $(2,0)$ to $(0,2)$.

## Limits

The bound is the worst case; a particular error may hardly grow.

## Exercises

1. $\kappa$ of a rotation?
2. Does multiplying $A$ by 100 change $\kappa$?

### Solutions

1. 1.
2. No.

## Summary

- $\kappa$ measures how close the ellipse is to a segment.
