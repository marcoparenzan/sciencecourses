# 15.3 e^(iθ) = cos θ + i sin θ, as motion on a circle

**Question.** What is $e^{i\pi}$?

**You need:** 15.2, 12.3. **You get:** Euler's formula, seen.

## The picture

Add the terms $(i\pi)^k/k!$ as arrows, head to tail. Each is the previous one turned by a quarter.

```ndsharp
var sum = new List<Complex> { 0 };
Complex term = 1;
for (int k = 0; k < 10; k++) { sum.Add(sum[^1] + term); term *= Complex.ImaginaryOne * PI / (k + 1); }
NewFigure(7, 6);
Circle();
Plot(sum.Select(z => z.Real).ToArray(), sum.Select(z => z.Imaginary).ToArray(), Blue, style: "o-", label: "partial sums");
Plot([-1], [0], Black, style: "o", markerSize: 10, label: "-1");
AxisEqual(); XLim(-4.5, 2.5); YLim(-2.5, 3.8); Grid(); Legend("center left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

A point $z(\theta) = e^{i\theta}$ obeys

$$z' = i z, \qquad z(0) = 1 \tag{1}$$

The velocity is the position turned by a quarter: always at right angles to it, of length 1. So the point runs round the unit circle at unit speed:

$$e^{i\theta} = \cos\theta + i\sin\theta \tag{2}$$

## Compute

```ndsharp
var z = Complex.Exp(Complex.ImaginaryOne * PI);
Console.WriteLine($"e^(i pi) = {Cx(z, "0.##########")}");
```

```text
e^(i pi) = -1
```

## Check

```ndsharp
foreach (var th in Linspace(-7, 7, 29))
    Check((Complex.Exp(Complex.ImaginaryOne * th) - new Complex(Cos(th), Sin(th))).Magnitude < 1e-12, "Euler");
Check((z + 1).Magnitude < 1e-12, "minus one");
Console.WriteLine("half a turn");
```

```text
half a turn
```

### Answer

$e^{i\pi} = -1$: half a turn starting at 1.

## Limits

$\theta$ is in radians: only then is the speed 1.

## Exercises

1. $e^{i\pi/2}$?
2. $\cos\theta$ with exponentials?

### Solutions

1. $i$.
2. $(e^{i\theta} + e^{-i\theta})/2$.

## Summary

- An imaginary exponent is rotation.
