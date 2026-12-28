# 20.1 Floating point: what is stored

**Question.** Why is $0.1 + 0.2$ not equal to $0.3$ in a computer?

**You need:** 1.2. **You get:** what a `double` can and cannot hold.

## The picture

The representable numbers are dense near zero and sparse far from it.

```ndsharp
var values = new List<double>();
for (int e = -2; e <= 2; e++) for (int m = 0; m < 8; m++) values.Add((1 + m / 8.0) * Pow(2, e));
NewFigure(9, 2.5);
Plot(values.ToArray(), values.Select(_ => 0.0).ToArray(), Blue, style: "o", markerSize: 4);
Title("a toy format with 3 bits of fraction");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A `double` is $\pm(1.f)\times2^e$ with 52 bits of $f$. Every operation returns the nearest such number:

$$\mathrm{fl}(a \circ b) = (a \circ b)(1 + \delta), \qquad |\delta| \le u = 2^{-53} \approx 1.1\times10^{-16} \tag{1}$$

$0.1$ has an infinite binary expansion, so it is already rounded when typed.

## Compute

```ndsharp
Console.WriteLine($"0.1 + 0.2 = {(0.1 + 0.2):G17}");
Console.WriteLine($"0.3       = {0.3:G17}");
Console.WriteLine($"(1e16 + 1) - 1e16 = {(1e16 + 1) - 1e16}");
Console.WriteLine($"as float, 0.1 = {(double)0.1f:G17}");
```

```text
0.1 + 0.2 = 0.30000000000000004
0.3       = 0.29999999999999999
(1e16 + 1) - 1e16 = 0
as float, 0.1 = 0.10000000149011612
```

## Check

```ndsharp
Check(0.1 + 0.2 != 0.3 && Abs(0.1 + 0.2 - 0.3) < 1e-16, "off by less than 1e-16");
Check(1.0 + Pow(2, -53) == 1.0 && 1.0 + Pow(2, -52) != 1.0, "the spacing at 1");
Console.WriteLine("compare with a tolerance");
```

```text
compare with a tolerance
```

### Answer

Each of the three numbers is rounded to a binary fraction, and the rounded sum differs from the rounded 0.3 in the last bit.

## Limits

Rounding errors are small one at a time; 20.2 is about when they grow.

## Exercises

1. Is $0.5 + 0.25 == 0.75$?
2. Is addition associative?

### Solutions

1. Yes: all are exact binary fractions.
2. No: $(10^{16} + 1) + 1 \ne 10^{16} + 2$.

## Summary

- About 16 digits, relative; compare with tolerances.
