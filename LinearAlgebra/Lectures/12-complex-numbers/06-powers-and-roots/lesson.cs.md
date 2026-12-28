# 12.6 Powers and roots

**Question.** Which numbers have $z^5 = 1$?

**You need:** 12.3. **You get:** de Moivre's rule and the roots of unity.

## The picture

```ndsharp
var roots = Arange(5).Map(k => Complex.FromPolarCoordinates(1, 2 * PI * k / 5));
NewFigure(6, 6);
Circle();
foreach (var r in roots) Arrow(r, Blue);
Plot(Real(Concat(roots, [roots[0]])), Imag(Concat(roots, [roots[0]])), Orange, style: "--", label: "regular pentagon");
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

From "lengths multiply, angles add":

$$\big(r(\cos\theta + i\sin\theta)\big)^n = r^n(\cos n\theta + i\sin n\theta) \tag{1}$$

So $z^n = 1$ needs $r = 1$ and $n\theta$ a whole number of turns:

$$z_k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0, \dots, n-1 \tag{2}$$

## Compute

```ndsharp
Console.WriteLine(Cx(roots, "0.###"));
Console.WriteLine($"sum of the roots = {Cx(roots.Aggregate(Complex.Zero, (s, z) => s + z), "0.###")}");
```

```text
[1  0.309+0.951i  -0.809+0.588i  -0.809-0.588i  0.309-0.951i]
sum of the roots = 0
```

## Check

```ndsharp
foreach (var r in roots) Check((Complex.Pow(r, 5) - 1).Magnitude < 1e-12, "fifth power is 1");
Check(roots.Aggregate(Complex.Zero, (s, z) => s + z).Magnitude < 1e-12, "they sum to zero");
Console.WriteLine("five roots");
```

```text
five roots
```

### Answer

The five corners of a regular pentagon on the unit circle, one of them at 1.

## Limits

$z^n = a$ has $n$ solutions for $a \ne 0$: there is no single "the" $n$-th root.

## Exercises

1. The roots of $z^4 = 1$?
2. One square root of $i$?

### Solutions

1. $1, i, -1, -i$.
2. $(1+i)/\sqrt2$.

## Summary

- Powers multiply the angle.
- The roots of unity are evenly spaced on the circle.
