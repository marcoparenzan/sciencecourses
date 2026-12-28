# 1.5 The dot product: angle and shadow

**Question.** What is the angle between $(3, 4)$ and $(4, 3)$, and how long is the shadow of the second on the first?

**You need:** 1.4, the cosine. **You get:** the one product that measures angles and projections.

## The picture

```ndsharp
double[] a = [3, 4], b = [4, 3];
double[] shadow = a.Map(x => Dot(a, b) / Dot(a, a) * x);

NewFigure();
Arrow(a, Blue, label: "a");
Arrow(b, Orange, label: "b");
Plot([b[0], shadow[0]], [b[1], shadow[1]], Gray, 1, "--");
Arrow(shadow, Black, label: "shadow of b on a", width: 3);
Grid(); AxisEqual(); XLim(-0.5, 6); YLim(-0.5, 5); Legend("lower right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The dashed line falls from the tip of $b$ at a right angle onto the line of $a$.

## Equations

$$a \cdot b = a_1 b_1 + a_2 b_2 \tag{1}$$
$$a \cdot b = \lVert a \rVert\,\lVert b \rVert \cos\theta \tag{2}$$

(2) follows from the law of cosines applied to the triangle with sides $a$, $b$ and $a - b$. The shadow of $b$ on the line of $a$ has length $\lVert b\rVert\cos\theta = a\cdot b / \lVert a\rVert$, and as a vector it is

$$\operatorname{proj}_a b = \frac{a \cdot b}{a \cdot a}\, a \tag{3}$$

## Compute

```ndsharp
double dot = Dot(a, b);
double angle = Degrees(Acos(dot / (Norm(a) * Norm(b))));
Console.WriteLine($"a.b = {dot}");
Console.WriteLine($"angle = {angle:0.##} degrees");
Console.WriteLine($"shadow length = {dot / Norm(a):0.##}, shadow = {Show(shadow, "0.##")}");
```

```text
a.b = 24
angle = 16.26 degrees
shadow length = 4.8, shadow = [2.88 3.84]
```

The sign tells whether two arrows agree:

```ndsharp
foreach (var deg in new[] { 0, 60, 90, 120, 180 })
{
    double[] u = [Cos(Radians(deg)), Sin(Radians(deg))];
    Console.WriteLine($"{deg,4} degrees: dot with (1, 0) = {Dot([1, 0], u):0.###}");
}
```

```text
   0 degrees: dot with (1, 0) = 1
  60 degrees: dot with (1, 0) = 0.5
  90 degrees: dot with (1, 0) = 0
 120 degrees: dot with (1, 0) = -0.5
 180 degrees: dot with (1, 0) = -1
```

## Check

What is left of $b$ after removing the shadow must be at right angles to $a$:

```ndsharp
double[] rest = b.Map(shadow, (x, y) => x - y);
Console.WriteLine($"rest = {Show(rest, "0.##")}, a.rest = {Dot(a, rest):0.##}");
Check(Abs(Dot(a, rest)) < 1e-12, "right angle");
```

```text
rest = [1.12 -0.84], a.rest = 0
```

### Answer

$\cos\theta = 24/25$, so $\theta \approx 16.26°$. The shadow is 4.8 long.

## Limits

Near $0°$ and $180°$ the arc cosine loses digits. The formula needs both arrows to be non-zero.

## Exercises

1. Find a vector at right angles to $(2, 5)$.
2. What is the angle between $(1, 0)$ and $(1, 1)$?

### Solutions

1. $(-5, 2)$, or any multiple.
2. $45°$.

## Summary

- Dot product: multiply component by component and add.
- It is zero exactly at right angles, positive below $90°$, negative above.
- It gives the shadow of one arrow on another, the idea behind all projections (9.3).
