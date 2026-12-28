# 16.7 Minima, maxima, saddles

**Question.** What is the origin for $f = x^2 + 4xy + y^2$?

**You need:** 16.5. **You get:** the second-derivative test in many variables.

## The picture

```ndsharp
NewFigure(12, 4.5);
var shapes = new (string Name, Func<double, double, double> F)[] {
    ("minimum", (x, y) => (x * x + y * y) / 3 - 1), ("maximum", (x, y) => 1 - (x * x + y * y) / 3),
    ("saddle", (x, y) => (x * x + 4 * x * y + y * y) / 9) };
for (int k = 0; k < 3; k++) { Subplot(1, 3, k + 1); Space(2, 22, k == 2 ? -88 : -50); Surface(shapes[k].F, 2, 30); Title(shapes[k].Name); }
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Near a point where the gradient vanishes,

$$f(x_0 + h) \approx f(x_0) + \tfrac12 h^\mathsf{T}Hh, \qquad H_{ij} = \frac{\partial^2 f}{\partial x_i\partial x_j} \tag{1}$$

$H$ positive definite: minimum. Negative definite: maximum. Mixed signs: saddle.

## Compute

```ndsharp
var H = Matrix([2, 4], [4, 2]);
Console.WriteLine($"eigenvalues of H: {Show(EigSymmetric(H).Values, "0.##")}");
double F(double x, double y) => x * x + 4 * x * y + y * y;
Console.WriteLine($"f(1,1) = {F(1, 1)}, f(1,-1) = {F(1, -1)}");
```

```text
eigenvalues of H: [6 -2]
f(1,1) = 6, f(1,-1) = -2
```

## Check

```ndsharp
Check(EigSymmetric(H).Values[0] > 0 && EigSymmetric(H).Values[1] < 0, "mixed signs");
Check(F(0.01, 0.01) > 0 && F(0.01, -0.01) < 0, "up one way, down the other");
Console.WriteLine("a saddle");
```

```text
a saddle
```

### Answer

A saddle, although both pure second derivatives are positive.

## Limits

With a zero eigenvalue the test decides nothing.

## Exercises

1. Classify $x^2 + xy + y^2$.
2. And $-x^2 - 3y^2$.

### Solutions

1. Minimum.
2. Maximum.

## Summary

- The signs of the eigenvalues of the Hessian give the shape.
