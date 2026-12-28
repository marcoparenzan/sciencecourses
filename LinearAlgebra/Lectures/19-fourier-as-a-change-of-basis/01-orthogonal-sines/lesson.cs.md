# 19.1 Sines and cosines as orthogonal directions

**Question.** Are $\sin x$ and $\sin 2x$ at right angles?

**You need:** 9.8, 6.1. **You get:** functions as perpendicular arrows.

## The picture

```ndsharp
var x = Linspace(0, 2 * PI, 400);
NewFigure(8, 4.5);
Plot(x, x.Map(Sin), Blue, label: "sin x"); Plot(x, x.Map(v => Sin(2 * v)), Orange, label: "sin 2x");
var product = x.Map(v => Sin(v) * Sin(2 * v));
FillBetween(x, x.Map(_ => 0.0), product, Gray, 0.4);
Legend("upper right"); Title("the areas of the product cancel");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

With $\langle f, g\rangle = \int_0^{2\pi} fg\,dx$, the functions $1, \cos kx, \sin kx$ are mutually orthogonal:

$$\langle \sin mx, \sin nx\rangle = \pi\,\delta_{mn} \quad (m, n \ge 1) \tag{1}$$

## Compute

```ndsharp
double Product(int m, int n) => Integral(v => Sin(m * v) * Sin(n * v), 0, 2 * PI);
Console.WriteLine($"<sin x, sin 2x> = {Product(1, 2):0.########}");
Console.WriteLine($"<sin x, sin x> = {Product(1, 1):0.########}");
```

```text
<sin x, sin 2x> = -0
<sin x, sin x> = 3.14159265
```

## Check

```ndsharp
for (int m = 1; m <= 4; m++)
    for (int n = 1; n <= 4; n++)
        Check(Abs(Product(m, n) - (m == n ? PI : 0)) < 1e-6, "orthogonality");
Console.WriteLine("a set of perpendicular directions");
```

```text
a set of perpendicular directions
```

### Answer

Yes: the integral of their product is zero.

## Limits

Orthogonality depends on the interval: on $[0, 1]$ these two are not orthogonal.

## Exercises

1. Length of $\sin x$?
2. $\langle 1, \cos x\rangle$?

### Solutions

1. $\sqrt\pi$.
2. 0.

## Summary

- Waves of different frequency are perpendicular.
