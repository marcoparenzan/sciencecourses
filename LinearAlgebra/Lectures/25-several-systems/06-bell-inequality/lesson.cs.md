# 25.6 Bell's inequality

**Question.** Could the outcomes of an entangled pair have been decided in advance?

**You need:** 25.3, 23.9. **You get:** the CHSH test.

## The picture

Two observers each pick one of two directions.

```ndsharp
double[] D(double degrees) => [Cos(Radians(degrees)), Sin(Radians(degrees))];
NewFigure(6, 6);
Circle();
Arrow(D(0), Blue, "a = 0°"); Arrow(D(90), Blue, "a' = 90°"); Arrow(D(45), Orange, "b = 45°"); Arrow(D(135), Orange, "b' = 135°");
AxisEqual(); XLim(-1.4, 1.4); YLim(-0.3, 1.4); Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

If each particle carried answers $\pm1$ for both directions in advance, then $a(b - b') + a'(b + b') = \pm2$, so

$$|S| = |E(a,b) - E(a,b') + E(a',b) + E(a',b')| \le 2 \tag{1}$$

Quantum mechanics with $(|00\rangle+|11\rangle)/\sqrt2$ gives $E(a,b) = \cos(a - b)$ in the $x$-$z$ plane, and $S = 2\sqrt2$.

## Compute

```ndsharp
var X = ComplexMatrix([0, 1], [1, 0]); var Z = ComplexMatrix([1, 0], [0, -1]);
double s = Sqrt(0.5);
Complex[] bell = [s, 0, 0, s];
Complex[,] Along(double deg) => Add(Scale(Cos(Radians(deg)), Z), Scale(Sin(Radians(deg)), X));
double E(double a, double b) => Inner(bell, Multiply(Kron(Along(a), Along(b)), bell)).Real;
double S = E(0, 45) - E(0, 135) + E(90, 45) + E(90, 135);
Console.WriteLine($"S = {S:0.####}");
var best = 0.0;
foreach (var a1 in new[] { -1, 1 }) foreach (var a2 in new[] { -1, 1 }) foreach (var b1 in new[] { -1, 1 }) foreach (var b2 in new[] { -1, 1 })
    best = Max(best, Abs(a1 * b1 - a1 * b2 + a2 * b1 + a2 * b2));
Console.WriteLine($"best with answers fixed in advance: {best}");
```

```text
S = 2.8284
best with answers fixed in advance: 2
```

## Check

```ndsharp
Check(Abs(S - 2 * Sqrt(2)) < 1e-9 && best == 2, "2 sqrt 2 against 2");
Console.WriteLine("the inequality is violated");
```

```text
the inequality is violated
```

### Answer

No, not by any local assignment: experiments give $S$ well above 2.

## Limits

The violation does not send messages: each observer alone sees pure chance (25.5).

## Exercises

1. $S$ for a product state can reach?
2. $E(a, a)$ here?

### Solutions

1. At most 2.
2. 1: perfect correlation.

## Summary

- Correlations of entangled pairs exceed what stored answers allow.
