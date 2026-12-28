# 15.1 e^x: the quantity that grows at its own rate

**Question.** Money grows at 100 % a year, credited more and more often. What is the limit after one year?

**You need:** 14.2. **You get:** the number $e$ and the function $e^x$.

## The picture

```ndsharp
var t = Linspace(0, 1, 101);
NewFigure(7, 4.5);
foreach (var (n, color) in new[] { (1, Gray), (4, Orange), (100, Blue) })
    Plot(t, t.Map(x => Pow(1 + 1.0 / n, Floor(x * n + 1e-9))), color, 2, label: $"{n} times a year");
Plot(t, t.Map(Exp), Black, style: "--", label: "e^t");
XLabel("years"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$n$ small steps of size $x/n$:

$$e^x = \lim_{n\to\infty}\Big(1 + \frac{x}{n}\Big)^n \tag{1}$$

The result satisfies

$$\frac{d}{dx}e^x = e^x, \qquad e^0 = 1, \qquad e^{a+b} = e^a e^b \tag{2}$$

The first two determine the function.

## Compute

```ndsharp
foreach (var n in new[] { 1, 12, 365, 1_000_000 }) Console.WriteLine($"n = {n,7}: {Pow(1 + 1.0 / n, n):0.000000}");
Console.WriteLine($"e = {E:0.000000}");
```

```text
n =       1: 2.000000
n =      12: 2.613035
n =     365: 2.714567
n = 1000000: 2.718280
e = 2.718282
```

## Check

```ndsharp
Check(Abs(Pow(1 + 1e-6, 1e6) - E) < 1e-5, "limit");
Check(Abs((Exp(1 + 1e-6) - Exp(1)) / 1e-6 - Exp(1)) < 1e-4, "its own derivative");
Console.WriteLine("e = 2.71828...");
```

```text
e = 2.71828...
```

### Answer

$e \approx 2.71828$.

## Limits

The limit converges slowly: with $n = 10^6$ only about five digits are right.

## Exercises

1. Which function solves $y' = 3y$, $y(0) = 2$?
2. $e^{\ln 5}$?

### Solutions

1. $2e^{3x}$.
2. 5.

## Summary

- $e^x$ is growth at a rate equal to the size.
