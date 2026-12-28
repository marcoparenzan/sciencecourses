# 22.5 Classification by projection

**Question.** Two clouds of points: along which direction are they best told apart?

**You need:** 22.2, 9.3. **You get:** Fisher's linear discriminant.

## The picture

```ndsharp
Seed(19);
double[] Point(double mx, double my) { double a = 2 * Randn(), b = 0.5 * Randn(); return [mx + 0.8 * a - 0.6 * b, my + 0.6 * a + 0.8 * b]; }
var first = Enumerable.Range(0, 200).Select(_ => Point(0, 0)).ToArray();
var second = Enumerable.Range(0, 200).Select(_ => Point(2.2, 0)).ToArray();
double[] Mean(double[][] c) => [c.Average(p => p[0]), c.Average(p => p[1])];
double[,] Scatter(double[][] c) { var m = Mean(c); var X = Matrix(c.Map(p => new[] { p[0] - m[0], p[1] - m[1] })); return Multiply(Transpose(X), X); }
var gap = Mean(second).Map(Mean(first), (p, q) => p - q);
var w = Solve(Add(Scatter(first), Scatter(second)), gap);
w = w.Map(v => v / Norm(w));
NewFigure(6, 6);
Plot(first.Map(p => p[0]), first.Map(p => p[1]), Blue, style: "o", markerSize: 3);
Plot(second.Map(p => p[0]), second.Map(p => p[1]), Orange, style: "o", markerSize: 3);
Arrow(w.Map(v => 3 * v), Black, "discriminant direction");
AxisEqual(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Maximise the separation of the projected means against the spread:

$$w \propto S_W^{-1}(\mu_2 - \mu_1) \tag{1}$$

Then classify by comparing $w^\mathsf{T}x$ with a threshold: a hyperplane.

## Compute

```ndsharp
double Accuracy(double[] dir)
{
    double threshold = (Dot(dir, Mean(first)) + Dot(dir, Mean(second))) / 2;
    return (first.Count(p => Dot(dir, p) < threshold) + second.Count(p => Dot(dir, p) >= threshold)) / 400.0;
}
var straight = gap.Map(v => v / Norm(gap));
Console.WriteLine($"accuracy along the means: {Accuracy(straight):0.###}, along Fisher: {Accuracy(w):0.###}");
```

```text
accuracy along the means: 0.743, along Fisher: 0.913
```

## Check

```ndsharp
Check(Accuracy(w) > 0.85 && Accuracy(w) > Accuracy(straight) + 0.1, "clearly better than the line of the means");
Console.WriteLine("the shape of the clouds matters");
```

```text
the shape of the clouds matters
```

### Answer

Not along the line joining the means, but along that line corrected by the inverse scatter matrix.

## Limits

It assumes clouds of similar shape separable by a flat boundary.

## Exercises

1. When is $w$ parallel to $\mu_2 - \mu_1$?
2. The boundary in 3D?

### Solutions

1. When $S_W$ is a multiple of $I$.
2. A plane.

## Summary

- A classifier can be one dot product.
