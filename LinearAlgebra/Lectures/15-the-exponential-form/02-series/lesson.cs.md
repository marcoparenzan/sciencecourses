# 15.2 The series of the exponential

**Question.** How many terms of the series give $e^2$ to three decimals?

**You need:** 15.1. **You get:** the formula that also works for matrices.

## The picture

```ndsharp
double Partial(double x, int n) { double s = 0, term = 1; for (int k = 0; k <= n; k++) { s += term; term *= x / (k + 1); } return s; }
var x = Linspace(-3, 3, 121);
NewFigure(7, 4.5);
foreach (var (n, color) in new[] { (1, Gray), (2, Orange), (4, Green) })
    Plot(x, x.Map(v => Partial(v, n)), color, label: $"up to x^{n}");
Plot(x, x.Map(Exp), Black, 2, label: "e^x");
YLim(-3, 15); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The only power series with $f' = f$ and $f(0) = 1$:

$$e^x = \sum_{k=0}^\infty \frac{x^k}{k!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \cdots \tag{1}$$

It converges for every $x$, because $k!$ beats $x^k$.

## Compute

```ndsharp
int needed = 0;
while (Abs(Partial(2, needed) - Exp(2)) >= 5e-4) needed++;
for (int n = 0; n <= needed; n += 2) Console.WriteLine($"up to x^{n}: {Partial(2, n):0.00000}");
Console.WriteLine($"highest power needed: {needed}");
```

```text
up to x^0: 1.00000
up to x^2: 5.00000
up to x^4: 7.00000
up to x^6: 7.35556
up to x^8: 7.38730
highest power needed: 9
```

## Check

```ndsharp
Check(needed == 9, "nine");
Check(Abs(Partial(2, 30) - Exp(2)) < 1e-12, "converges");
Console.WriteLine("ten terms");
```

```text
ten terms
```

### Answer

Ten terms, up to $x^9$.

## Limits

For large negative $x$ the terms are huge and cancel: the sum is useless in floating point. Compute $1/e^{|x|}$ instead.

## Exercises

1. The series of $e^{-x}$?
2. Differentiate (1) term by term.

### Solutions

1. Alternating signs.
2. Each term becomes the previous one.

## Summary

- $e^x = \sum x^k/k!$: only sums and products, so it applies to anything that can be multiplied.
