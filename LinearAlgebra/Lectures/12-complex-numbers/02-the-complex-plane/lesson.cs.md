# 12.2 The complex plane

**Question.** What is the distance between $3+4i$ and $-1+i$?

**You need:** 12.1, 1.4. **You get:** complex numbers as points; modulus and argument.

## The picture

```ndsharp
Complex z = new(3, 4), w = new(-1, 1);
NewFigure(6, 6);
Arrow(z, Blue, "z = 3+4i"); Arrow(w, Orange, "w = -1+i");
Plot([w.Real, z.Real], [w.Imaginary, z.Imaginary], Gray, style: "--");
AxisEqual(); XLim(-3, 5); YLim(-2, 5); XLabel("real part"); YLabel("imaginary part"); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The number $z = a + bi$ is the point $(a, b)$. Its **modulus** is its length, its **argument** the angle from the positive real axis:

$$|z| = \sqrt{a^2 + b^2}, \qquad \arg z = \operatorname{atan2}(b, a) \tag{1}$$

Addition is the addition of arrows, and $|z - w|$ is the distance of the two points.

## Compute

```ndsharp
Console.WriteLine($"|z| = {z.Magnitude}, arg z = {Degrees(z.Phase):0.##} degrees");
Console.WriteLine($"z + w = {Cx(z + w)}");
Console.WriteLine($"|z - w| = {(z - w).Magnitude}");
```

```text
|z| = 5, arg z = 53.13 degrees
z + w = 2+5i
|z - w| = 5
```

## Check

```ndsharp
Check(z.Magnitude == 5 && Abs((z - w).Magnitude - 5) < 1e-12, "both lengths are 5");
Check((z + w).Magnitude <= z.Magnitude + w.Magnitude, "triangle inequality");
Console.WriteLine("distance 5");
```

```text
distance 5
```

### Answer

5, the length of $z - w = 4 + 3i$.

## Limits

The argument is defined only up to whole turns, and $0$ has none.

## Exercises

1. Which numbers have $|z| = 1$?
2. Argument of $-2$?

### Solutions

1. The unit circle.
2. $180^\circ$.

## Summary

- A complex number is a point, or an arrow.
- Modulus is length; argument is angle.
