# 12.3 Product: lengths multiply, angles add

**Question.** What does multiplication by $1+i$ do to the plane?

**You need:** 12.2. **You get:** the geometry of the product.

## The picture

```ndsharp
Complex a = new(1, 1);
double[] xs = [0, 2, 2, 0, 0], ys = [0, 0, 1, 1, 0];
var corners = xs.Map(ys, (x, y) => a * new Complex(x, y));
NewFigure(6, 6);
Polygon(xs, ys, Blue, label: "a rectangle");
Polygon(Real(corners), Imag(corners), Orange, label: "times 1+i");
AxisEqual(); XLim(-2, 3); YLim(-1, 4); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$(a+bi)(c+di) = (ac - bd) + (ad + bc)i \tag{1}$$

from which

$$|zw| = |z|\,|w|, \qquad \arg(zw) = \arg z + \arg w \tag{2}$$

Multiplying by $w$ **turns by $\arg w$ and stretches by $|w|$**.

## Compute

```ndsharp
Console.WriteLine($"|1+i| = {a.Magnitude:0.####}, angle = {Degrees(a.Phase):0.##}");
Console.WriteLine($"(2+i)(1+i) = {Cx(new Complex(2, 1) * a)}");
```

```text
|1+i| = 1.4142, angle = 45
(2+i)(1+i) = 1+3i
```

## Check

Fifty random pairs obey (2):

```ndsharp
Seed(1);
for (int k = 0; k < 50; k++)
{
    Complex z = new(Randn(), Randn()), w = new(Randn(), Randn());
    Check(Abs((z * w).Magnitude - z.Magnitude * w.Magnitude) < 1e-12, "lengths multiply");
    Check((z * w / Complex.FromPolarCoordinates((z * w).Magnitude, z.Phase + w.Phase) - 1).Magnitude < 1e-12, "angles add");
}
Check(Abs(a.Magnitude - Sqrt(2)) < 1e-12 && Abs(Degrees(a.Phase) - 45) < 1e-12, "sqrt 2, 45 degrees");
Console.WriteLine("lengths multiply, angles add");
```

```text
lengths multiply, angles add
```

### Answer

A turn by $45^\circ$ and a stretch by $\sqrt2$.

## Limits

This product exists in the plane. There is no such product of arrows in space.

## Exercises

1. $(1+i)^2$?
2. Which $w$ turns by $90^\circ$ and doubles?

### Solutions

1. $2i$.
2. $2i$.

## Summary

- Lengths multiply, angles add.
- Multiplication by a number is a turn and a stretch.
