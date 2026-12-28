# 24.10 Perturbation theory

**Question.** How does a small coupling $\epsilon$ shift the levels of $\mathrm{diag}(1, 3)$?

**You need:** 16.8, 24.4. **You get:** eigenvalues near known ones.

## The picture

```ndsharp
var eps = Linspace(0, 1.5, 100);
double[] Levels(double e) => EigSymmetric(Matrix([1, e], [e, 3])).Values;
NewFigure(8, 5);
Plot(eps, eps.Map(e => Levels(e)[0]), Blue, 2, label: "exact"); Plot(eps, eps.Map(e => Levels(e)[1]), Blue, 2);
Plot(eps, eps.Map(e => 3 + e * e / 2), Orange, style: "--", label: "second order"); Plot(eps, eps.Map(e => 1 - e * e / 2), Orange, style: "--");
XLabel("coupling ε"); YLabel("energy"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For $H = H_0 + \epsilon V$ with non-degenerate levels $E_n^0$:

$$E_n \approx E_n^0 + \epsilon V_{nn} + \epsilon^2\sum_{m\ne n}\frac{|V_{mn}|^2}{E_n^0 - E_m^0} \tag{1}$$

Here $E \approx 1 - \epsilon^2/2$ and $3 + \epsilon^2/2$: **levels repel**.

## Compute

```ndsharp
foreach (var e in new[] { 0.1, 0.5, 1.5 }) Console.WriteLine($"ε = {e}: exact {Levels(e)[1]:0.#####}, second order {1 - e * e / 2:0.#####}");
```

```text
ε = 0.1: exact 0.99501, second order 0.995
ε = 0.5: exact 0.88197, second order 0.875
ε = 1.5: exact 0.19722, second order -0.125
```

## Check

```ndsharp
Check(Abs(Levels(0.1)[1] - (1 - 0.005)) < 1e-4, "good for small coupling");
Check(Abs(Levels(1.5)[1] - (1 - 1.125)) > 0.1, "poor for large coupling");
Console.WriteLine("levels repel");
```

```text
levels repel
```

### Answer

The lower moves down and the upper up, both by about $\epsilon^2/2$.

## Limits

The series needs $\epsilon|V_{mn}|$ small against the level spacing; degenerate levels need diagonalising $V$ among them first.

## Exercises

1. First-order shift here, and why?
2. Exact eigenvalues?

### Solutions

1. Zero: $V$ has zero diagonal.
2. $2 \pm \sqrt{1+\epsilon^2}$.

## Summary

- Small couplings shift levels by computable amounts.
