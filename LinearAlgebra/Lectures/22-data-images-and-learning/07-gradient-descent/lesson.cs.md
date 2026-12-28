# 22.7 Gradient descent on a quadratic

**Question.** Why does downhill walking crawl along a narrow valley?

**You need:** 16.4, 14.4. **You get:** the role of the condition number in training.

## The picture

```ndsharp
double[,] A = Matrix([1, 0], [0, 25]);
double[][] Walk(double step, int count)
{
    var path = new List<double[]> { new double[] { 4, 1 } };
    for (int k = 0; k < count; k++) path.Add(path[^1].Map(Multiply(A, path[^1]), (x, g) => x - step * g));
    return path.ToArray();
}
var g = Linspace(-4.5, 4.5, 60); var h = Linspace(-1.5, 1.5, 60);
NewFigure(9, 4.5);
Contour(g, h, h.Map(v => g.Map(u => 0.5 * (u * u + 25 * v * v))), [0.5, 2, 4.5, 8, 12.5], Gray);
var zig = Walk(0.075, 30);
Plot(zig.Map(p => p[0]), zig.Map(p => p[1]), Orange, style: "o-", label: "step 0.075");
var slow = Walk(0.02, 30);
Plot(slow.Map(p => p[0]), slow.Map(p => p[1]), Blue, style: "o-", label: "step 0.02");
Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For $f = \tfrac12x^\mathsf{T}Ax$: $x_{k+1} = (I - \eta A)x_k$. It converges when $\eta < 2/\lambda_{\max}$; the best step is $2/(\lambda_{\max} + \lambda_{\min})$, with rate

$$\frac{\kappa - 1}{\kappa + 1} \tag{1}$$

## Compute

```ndsharp
double Rate(double step) => Max(Abs(1 - step * 1), Abs(1 - step * 25));
foreach (var step in new[] { 0.02, 2.0 / 26, 0.079, 0.081 }) Console.WriteLine($"step {step:0.####}: factor {Rate(step):0.###}");
```

```text
step 0.02: factor 0.98
step 0.0769: factor 0.923
step 0.079: factor 0.975
step 0.081: factor 1.025
```

## Check

```ndsharp
Check(Abs(Rate(2.0 / 26) - 24.0 / 26) < 1e-12, "(k-1)/(k+1)");
Check(Rate(0.081) > 1 && Norm(Walk(0.081, 50)[^1]) > 1, "diverges just above 2/25");
Console.WriteLine("steep directions limit the step, flat ones set the time");
```

```text
steep directions limit the step, flat ones set the time
```

### Answer

The step is limited by the steepest direction, so the flat one advances very little each time.

## Limits

Real losses are not quadratic; momentum and rescaling help, as conjugate gradients do exactly here.

## Exercises

1. Steps needed when $A = I$ with $\eta = 1$?
2. Effect of rescaling $y$ by 5?

### Solutions

1. One.
2. $\kappa$ becomes 1.

## Summary

- Training speed is a matter of eigenvalue spread.
