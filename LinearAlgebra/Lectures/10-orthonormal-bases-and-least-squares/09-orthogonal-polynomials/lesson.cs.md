# 10.9 Orthogonal polynomials

**Question.** Which parabola is closest to $e^x$ on the whole interval $[-1,1]$?

**You need:** 9.8, 10.3. **You get:** Gram-Schmidt on functions.

## The picture

```ndsharp
Func<double, double>[] P = [x => 1, x => x, x => x * x - 1.0 / 3];
double Product(Func<double, double> f, Func<double, double> g) => Integral(x => f(x) * g(x), -1, 1);
var c = P.Select(p => Product(Exp, p) / Product(p, p)).ToArray();
double Best(double x) => c[0] * P[0](x) + c[1] * P[1](x) + c[2] * P[2](x);
var t = Linspace(-1, 1, 200);
NewFigure(10, 4);
Subplot(1, 2, 1); foreach (var (p, color) in new[] { (P[0], Blue), (P[1], Orange), (P[2], Green) }) Plot(t, t.Map(p), color, 2); Grid(); Title("orthogonal on [-1, 1]");
Subplot(1, 2, 2); Plot(t, t.Map(Exp), Black, 2, label: "exp"); Plot(t, t.Map(Best), Blue, 2, "--", label: "best parabola"); Grid(); Legend("upper left"); Title("closest");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $\langle f,g\rangle = \int_{-1}^1 fg$, Gram-Schmidt on $1, x, x^2$ gives the **Legendre** polynomials $1,\ x,\ x^2 - \tfrac13$. Being orthogonal, each coefficient is found alone:

$$c_k = \frac{\langle f, p_k\rangle}{\langle p_k, p_k\rangle} \tag{1}$$

## Compute

```ndsharp
Console.WriteLine($"c = {Show(c, "0.####")}");
Console.WriteLine($"<1, x^2 - 1/3> = {Product(P[0], P[2]):0.##E+0}");
```

```text
c = [1.1752 1.1036 0.5367]
<1, x^2 - 1/3> = 4.16E-17
```

## Check

The error is orthogonal to all three, and Taylor's parabola is worse:

```ndsharp
Func<double, double> error = x => Exp(x) - Best(x);
foreach (var p in P) Check(Abs(Product(error, p)) < 1e-9, "orthogonal error");
double mine = Sqrt(Product(error, error));
Func<double, double> taylor = x => Exp(x) - (1 + x + x * x / 2);
double other = Sqrt(Product(taylor, taylor));
Console.WriteLine($"error: best {mine:0.####}, Taylor {other:0.####}");
Check(mine < other, "best is better");
```

```text
error: best 0.038, Taylor 0.0948
```

### Answer

$c_0 + c_1 x + c_2(x^2 - \tfrac13)$ with $c \approx (1.1752, 1.1036, 0.5367)$.

## Limits

"Closest" depends on the inner product: with another weight we get other polynomials (Chebyshev among them).

## Exercises

1. What is the next Legendre polynomial?
2. Why do the lower coefficients not change when the degree grows?

### Solutions

1. $x^3 - \tfrac35 x$.
2. Because of orthogonality.

## Summary

- Functions have projections.
- With an orthogonal basis each coefficient is independent.
