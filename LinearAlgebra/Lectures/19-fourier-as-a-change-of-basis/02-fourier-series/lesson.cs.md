# 19.2 Fourier series as coordinates

**Question.** How much of $\sin 3x$ is there in a square wave?

**You need:** 19.1, 10.1. **You get:** coefficients by projection.

## The picture

```ndsharp
var x = Linspace(0, 2 * PI, 600);
double Square(double v) => v < PI ? 1 : -1;
NewFigure(8, 4.5);
Plot(x, x.Map(Square), Gray, 2, label: "square wave");
foreach (var (terms, color) in new[] { (1, Blue), (3, Orange), (10, Green) })
    Plot(x, x.Map(v => Arange(terms).Map(k => 4 / (PI * (2 * k + 1)) * Sin((2 * k + 1) * v)).Sum()), color, label: $"{terms} terms");
Legend("lower left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With orthogonal directions, each coordinate is a projection:

$$b_k = \frac{\langle f, \sin kx\rangle}{\langle \sin kx, \sin kx\rangle} = \frac1\pi\int_0^{2\pi} f(x)\sin kx\,dx \tag{1}$$

For the square wave $b_k = 4/(\pi k)$ for odd $k$, 0 for even.

## Compute

```ndsharp
var b = Arange(1, 8).Map(k => (Integral(v => Sin(k * v), 0, PI) - Integral(v => Sin(k * v), PI, 2 * PI)) / PI);
Console.WriteLine($"b1..b7 = {Show(b)}");
```

```text
b1..b7 = [1.2732 0.0000 0.4244 0.0000 0.2546 0.0000 0.1819]
```

## Check

```ndsharp
Check(Abs(b[2] - 4 / (3 * PI)) < 1e-6 && Abs(b[1]) < 1e-6, "b3 and b2");
Console.WriteLine("b3 = 4/(3 pi)");
```

```text
b3 = 4/(3 pi)
```

### Answer

$4/(3\pi) \approx 0.4244$.

## Limits

At a jump the partial sums overshoot by about 9 % of the jump, however many terms (Gibbs).

## Exercises

1. The average of the square wave: which coefficient?
2. Why no cosines here?

### Solutions

1. The constant term, 0.
2. The wave is odd.

## Summary

- A Fourier coefficient is a shadow on one wave.
