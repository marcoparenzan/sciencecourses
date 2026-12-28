# 22.4 Regularised least squares

**Question.** A polynomial of degree 9 goes through 10 noisy points and oscillates wildly. How can it be tamed?

**You need:** 10.8, 17.7. **You get:** ridge regression.

## The picture

```ndsharp
Seed(18);
var x = Linspace(0, 1, 10);
var y = x.Map(v => Sin(2 * PI * v) + 0.2 * Randn());
double[,] Design(double[] t) => Matrix(t.Map(v => Arange(10).Map(k => Pow(v, k))));
var A = Design(x);
double[] Fit(double lambda) => Solve(Add(Multiply(Transpose(A), A), Scale(lambda, Identity(10))), Multiply(Transpose(A), y));
var fine = Linspace(0, 1, 200);
NewFigure(8, 4.5);
Plot(x, y, Black, style: "o", label: "data");
Plot(fine, Multiply(Design(fine), Solve(A, y)), Orange, label: "no penalty");
Plot(fine, Multiply(Design(fine), Fit(1e-4)), Blue, 2, label: "λ = 0.0001");
Plot(fine, fine.Map(v => Sin(2 * PI * v)), Gray, style: "--", label: "truth");
YLim(-2.2, 2.2); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$\min_x |Ax - b|^2 + \lambda|x|^2 \quad\Longrightarrow\quad (A^\mathsf{T}A + \lambda I)x = A^\mathsf{T}b \tag{1}$$

In SVD terms each direction is damped by $\sigma^2/(\sigma^2+\lambda)$: the weak ones, which carry the noise, almost vanish.

## Compute

```ndsharp
var free = Solve(A, y); var ridge = Fit(1e-4);
Console.WriteLine($"size of the coefficients: free {Norm(free):0.#}, ridge {Norm(ridge):0.##}");
double Off(double[] c) => Rms(Multiply(Design(fine), c).Map(fine, (p, t) => p - Sin(2 * PI * t)));
Console.WriteLine($"distance from the truth: free {Off(free):0.###}, ridge {Off(ridge):0.###}");
```

```text
size of the coefficients: free 1479709, ridge 19.15
distance from the truth: free 1.002, ridge 0.141
```

## Check

```ndsharp
Check(Norm(ridge) < Norm(free) / 10 && Off(ridge) < Off(free), "smaller and closer");
Console.WriteLine("a little bias, much less variance");
```

```text
a little bias, much less variance
```

### Answer

By penalising large coefficients.

## Limits

$\lambda$ must be chosen, usually on data kept aside.

## Exercises

1. $\lambda \to \infty$?
2. Is (1) always solvable for $\lambda > 0$?

### Solutions

1. $x \to 0$.
2. Yes: positive definite.

## Summary

- Penalties trade exactness for robustness.
