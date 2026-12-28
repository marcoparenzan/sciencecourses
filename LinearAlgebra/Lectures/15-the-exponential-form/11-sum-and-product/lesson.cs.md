# 15.11 e^(A+B) is not e^A·e^B

**Question.** When does the exponential of a sum split?

**You need:** 15.5, 3.4. **You get:** the price of not commuting.

## The picture

```ndsharp
double[,] A = Matrix([0, 1], [0, 0]), B = Matrix([0, 0], [-1, 0]);
var square = new[] { new double[] { 0, 0 }, [1, 0], [1, 1], [0, 1] };
NewFigure(6, 6);
foreach (var (M, color, label) in new[] { (Expm(Add(A, B)), Blue, "e^(A+B)"), (Multiply(Expm(A), Expm(B)), Orange, "e^A e^B") })
{
    var image = square.Map(p => Multiply(M, p));
    Polygon(image.Map(p => p[0]), image.Map(p => p[1]), color, label: label);
}
AxisEqual(); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

If $AB = BA$ then $e^{A+B} = e^Ae^B$. Otherwise the second-order terms differ:

$$e^{tA}e^{tB} - e^{t(A+B)} = \tfrac{t^2}{2}(AB - BA) + O(t^3) \tag{1}$$

But in the limit of small alternating steps (Trotter):

$$e^{A+B} = \lim_{n\to\infty}\big(e^{A/n}e^{B/n}\big)^n \tag{2}$$

## Compute

```ndsharp
Console.WriteLine("e^(A+B) =\n" + Show(Expm(Add(A, B)), "0.###"));
Console.WriteLine("e^A e^B =\n" + Show(Multiply(Expm(A), Expm(B)), "0.###"));
double Gap(int n) => Subtract(Power(Multiply(Expm(Scale(1.0 / n, A)), Expm(Scale(1.0 / n, B))), n), Expm(Add(A, B))).Cast<double>().Max(Math.Abs);
foreach (var n in new[] { 1, 10, 100 }) Console.WriteLine($"n = {n}: largest difference {Gap(n):0.####}");
```

```text
e^(A+B) =
[   0.54  0.841 ]
[ -0.841   0.54 ]
e^A e^B =
[  0  1 ]
[ -1  1 ]
n = 1: largest difference 0.5403
n = 10: largest difference 0.0425
n = 100: largest difference 0.0042
```

## Check

```ndsharp
Check(Gap(1) > 0.3, "not equal");
Check(Gap(1000) < 1e-3, "Trotter limit");
Console.WriteLine("equal only in the limit, or when they commute");
```

```text
equal only in the limit, or when they commute
```

### Answer

When $A$ and $B$ commute.

## Limits

Commuting is sufficient, not necessary.

## Exercises

1. Is $e^{A}e^{-A} = I$?
2. $e^{2I + B}$?

### Solutions

1. Yes: $A$ commutes with $-A$.
2. $e^2 e^B$.

## Summary

- Order matters in the exponent too.
