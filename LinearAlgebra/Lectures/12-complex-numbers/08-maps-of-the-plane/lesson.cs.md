# 12.8 Maps of the complex plane

**Question.** What does $z \mapsto z^2$ do to a square grid, and is it linear?

**You need:** 12.3, 2.1. **You get:** the difference between linear and non-linear maps, seen.

## The picture

```ndsharp
void Grid_(Func<Complex, Complex> f, string color)
{
    foreach (var a in Linspace(0, 1, 6))
    {
        var t = Linspace(0, 1, 60);
        foreach (var line in new[] { t.Map(s => f(new Complex(a, s))), t.Map(s => f(new Complex(s, a))) })
            Plot(Real(line), Imag(line), color, 0.8);
    }
}
NewFigure(10, 5);
Subplot(1, 2, 1); Grid_(z => new Complex(1, 1) * z, Blue); AxisEqual(); Title("(1+i) z");
Subplot(1, 2, 2); Grid_(z => z * z, Orange); AxisEqual(); Title("z squared");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$z \mapsto az$ is linear: straight lines stay straight and evenly spaced. $z \mapsto z^2$ is not:

$$(z+w)^2 = z^2 + w^2 + 2zw \tag{1}$$

Near a point $z_0$ it still looks like a turn and a stretch, by the number $2z_0$:

$$(z_0 + h)^2 \approx z_0^2 + 2z_0\,h \tag{2}$$

## Compute

```ndsharp
Complex z0 = new(0.5, 0.5), h = new(1e-4, 2e-4);
Console.WriteLine($"exact change  {Cx((z0 + h) * (z0 + h) - z0 * z0, "0.########")}");
Console.WriteLine($"linear change {Cx(2 * z0 * h, "0.########")}");
```

```text
exact change  -0.00010003+0.00030004i
linear change -0.0001+0.0003i
```

## Check

```ndsharp
Complex z = new(1, 0), w = new(0, 1);
Check(((z + w) * (z + w) - z * z - w * w).Magnitude > 1, "not additive");
Check(((z0 + h) * (z0 + h) - z0 * z0 - 2 * z0 * h).Magnitude < 2 * h.Magnitude * h.Magnitude, "error of second order");
Console.WriteLine("curved far away, a turn-and-stretch nearby");
```

```text
curved far away, a turn-and-stretch nearby
```

### Answer

It bends the lines into parabolas, so it is not linear; yet the curves still cross at right angles.

## Limits

At $z_0 = 0$ the linear part vanishes and angles are doubled.

## Exercises

1. Is $z \mapsto \bar z$ linear over the reals?
2. Is it multiplication by some complex number?

### Solutions

1. Yes.
2. No: it is a mirror, with determinant $-1$.

## Summary

- Linear: straight grid stays a straight grid.
- Smooth maps are linear only up close.
