# 20.2 Conditioning and stability

**Question.** An answer is wrong: is the problem to blame, or the method?

**You need:** 17.8, 20.1. **You get:** the two different culprits.

## The picture

Computing $1 - \cos x$ for small $x$: the problem is harmless, one formula is not.

```ndsharp
var x = Logspace(-9, -1, 100);
double Bad(double v) => 1 - Cos(v);
double Good(double v) => 2 * Pow(Sin(v / 2), 2);
NewFigure(8, 4.5);
Loglog(x, x.Map(v => Abs(Bad(v) - Good(v)) / Good(v) + 1e-17), Orange, 2, label: "relative error of 1 - cos x");
XLabel("x"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

**Conditioning** belongs to the problem: how much the exact answer moves when the data move ($\kappa$). **Stability** belongs to the algorithm: a stable one gives the exact answer to nearby data. Then

$$\text{error} \lesssim \kappa \times u \tag{1}$$

## Compute

```ndsharp
double t = 1e-8;
Console.WriteLine($"1 - cos(1e-8)      = {Bad(t):G6}");
Console.WriteLine($"2 sin^2(1e-8 / 2)  = {Good(t):G6}");
```

```text
1 - cos(1e-8)      = 0
2 sin^2(1e-8 / 2)  = 5E-17
```

## Check

```ndsharp
Check(Bad(t) == 0 && Abs(Good(t) / 5e-17 - 1) < 1e-9, "all digits lost against none");
Console.WriteLine("same mathematics, different arithmetic");
```

```text
same mathematics, different arithmetic
```

### Answer

Look at $\kappa$: if it is small and the result is bad, the method is unstable. Here subtracting two nearly equal numbers throws the digits away.

## Limits

No algorithm can rescue an ill-conditioned problem from uncertain data.

## Exercises

1. Which is ill-conditioned: a rotation or nearly parallel equations?
2. A stable way for $\sqrt{x+1} - \sqrt x$, large $x$?

### Solutions

1. The equations.
2. $1/(\sqrt{x+1} + \sqrt x)$.

## Summary

- Conditioning: the question. Stability: the method.
