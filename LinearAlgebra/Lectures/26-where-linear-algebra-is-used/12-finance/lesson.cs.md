# 26.12 Finance

**Question.** How should money be split between two assets to make the risk as small as possible?

**You need:** 16.5, 16.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Risk of a portfolio | covariance matrix | quadratic form (16.3) |
| Least risk, or best return for a risk | covariance matrix | solve (5.3) |
| Common factors behind many prices | returns matrix | principal components (17.5) |
| Pricing without arbitrage | payoff matrix | column space (7.1) |

## The picture

```ndsharp
double[,] S = Matrix([0.04, 0.006], [0.006, 0.09]);
var w1 = Linspace(0, 1, 101);
var risk = w1.Map(a => Sqrt(Dot([a, 1 - a], Multiply(S, new[] { a, 1 - a }))));
var best = Solve(S, [1, 1]);
var w = best.Map(v => v / best.Sum());
NewFigure(7, 4.5);
Plot(w1, risk, Blue, 2);
Plot([w[0]], [Sqrt(Dot(w, Multiply(S, w)))], Black, style: "o", markerSize: 9, label: "least risk");
XLabel("share in asset 1"); YLabel("standard deviation"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With covariance $\Sigma$ the variance is $w^\mathsf{T}\Sigma w$. Minimising it with $\sum w = 1$ gives

$$w = \frac{\Sigma^{-1}\mathbf{1}}{\mathbf{1}^\mathsf{T}\Sigma^{-1}\mathbf{1}} \tag{1}$$

## Compute

```ndsharp
Console.WriteLine($"shares {Show(w, "0.####")}, standard deviation {Sqrt(Dot(w, Multiply(S, w))):0.####}");
```

```text
shares [0.7119 0.2881], standard deviation 0.1738
```

## Check

```ndsharp
Check(Sqrt(Dot(w, Multiply(S, w))) <= risk.Min() + 1e-9, "no mix on the curve is safer");
Check(Sqrt(Dot(w, Multiply(S, w))) < 0.2, "safer than either asset alone");
Console.WriteLine("diversification");
```

```text
diversification
```

### Answer

About 71 % and 29 %: safer than holding either one alone.

## Limits

The numbers are invented for the example. Real covariances are estimated from past data and change; this is not investment advice.
