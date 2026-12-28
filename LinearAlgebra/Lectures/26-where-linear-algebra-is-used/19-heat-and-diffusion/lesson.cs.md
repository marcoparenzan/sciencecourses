# 26.19 Heat, diffusion and fields

**Question.** A rod is held at 100 degrees at one end and 0 at the other. What is the temperature along it, and how does it get there?

**You need:** 13.10, 15.6.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Steady temperature, electrostatics | discrete Laplacian | sparse solve (5.9) |
| Cooling and diffusion in time | discrete Laplacian | exponential (15.6) |
| Waves | discrete Laplacian | normal modes (16.9) |
| Fluids and weather | very large sparse matrices | iterative solvers |

## The picture

```ndsharp
int n = 9;
var L = new double[n, n];
for (int i = 0; i < n; i++) { L[i, i] = -2; if (i > 0) L[i, i - 1] = L[i - 1, i] = 1; }
var b = new double[n]; b[0] = 100;
var steady = Solve(Scale(-1, L), b);
var x = Arange(1, n + 1);
NewFigure(8, 4.5);
foreach (var t in new[] { 1.0, 5.0, 20.0 })
    Plot(x, steady.Map(Multiply(Expm(Scale(t, L)), steady), (s, d) => s - d), Gray, label: $"t = {t}");
Plot(x, steady, Blue, 2, "o-", "steady");
XLabel("position"); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $L$ the second differences and $b$ the hot end:

$$u' = Lu + b, \qquad u_\infty = -L^{-1}b, \qquad u(t) = u_\infty - e^{Lt}u_\infty \tag{1}$$

starting from a cold rod.

## Compute

```ndsharp
Console.WriteLine($"steady temperatures {Show(steady, "0.#")}");
Console.WriteLine($"slowest rate {EigSymmetric(L).Values[0]:0.####}");
```

```text
steady temperatures [90 80 70 60 50 40 30 20 10]
slowest rate -0.0979
```

## Check

```ndsharp
Check(steady.Map(x, (s, i) => Abs(s - 10 * (10 - i))).Max() < 1e-9, "a straight line from 90 to 10");
Check(EigSymmetric(L).Values.All(v => v < 0), "everything relaxes");
Console.WriteLine("linear profile");
```

```text
linear profile
```

### Answer

A straight line from 100 to 0, approached at a pace set by the smallest eigenvalue.

## Limits

One dimension and a uniform rod; in two or three the matrices grow quickly.
