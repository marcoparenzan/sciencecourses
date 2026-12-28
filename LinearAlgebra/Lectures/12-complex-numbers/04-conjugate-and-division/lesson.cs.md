# 12.4 Conjugate and division

**Question.** What is $(3+4i)/(1+2i)$?

**You need:** 12.3. **You get:** the mirror $\bar z$ and how to divide.

## The picture

```ndsharp
Complex z = new(3, 4), w = new(1, 2);
NewFigure(6, 6);
Arrow(w, Blue, "w"); Arrow(Complex.Conjugate(w), Orange, "conjugate of w");
Arrow(z / w, Green, "z / w");
AxisEqual(); XLim(-1, 4); YLim(-3, 3); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The **conjugate** $\bar w = c - di$ is the mirror image in the real axis, and

$$w\bar w = |w|^2 \tag{1}$$

is real. So to divide, multiply top and bottom by $\bar w$:

$$\frac{z}{w} = \frac{z\bar w}{|w|^2}, \qquad w \ne 0 \tag{2}$$

## Compute

```ndsharp
Console.WriteLine($"w * conj(w) = {Cx(w * Complex.Conjugate(w))}");
Console.WriteLine($"z * conj(w) = {Cx(z * Complex.Conjugate(w))}");
Console.WriteLine($"z / w = {Cx(z / w)}");
```

```text
w * conj(w) = 5
z * conj(w) = 11-2i
z / w = 2.2-0.4i
```

## Check

```ndsharp
Check((z / w - new Complex(2.2, -0.4)).Magnitude < 1e-12, "11/5 - 2/5 i");
Check((z / w * w - z).Magnitude < 1e-12, "division undoes multiplication");
Console.WriteLine("quotient verified");
```

```text
quotient verified
```

### Answer

$(11 - 2i)/5 = 2.2 - 0.4i$.

## Limits

Division by zero is not defined: the movement "multiply by 0" flattens the plane and cannot be undone.

## Exercises

1. $1/i$?
2. When is $\bar z = z$?

### Solutions

1. $-i$.
2. When $z$ is real.

## Summary

- Conjugation is a mirror; $z\bar z = |z|^2$.
- Dividing undoes the turn and the stretch.
