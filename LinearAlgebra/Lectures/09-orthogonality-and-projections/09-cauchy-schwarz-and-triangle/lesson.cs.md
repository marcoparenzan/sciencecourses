# 9.9 Cauchy-Schwarz and the triangle inequality

**Question.** Can two arrows of length 3 and 4 add up to an arrow of length 8?

**You need:** 1.4, 9.3. **You get:** the two inequalities behind all estimates.

## The picture

```ndsharp
double[] t = Linspace(0, 2 * PI, 200);
NewFigure();
Plot(t.Map(s => 4 * Cos(s)), t.Map(s => 4 * Sin(s)), Gray, 1, label: "length 4");
Plot(t.Map(s => 4 + 3 * Cos(s)), t.Map(s => 3 * Sin(s)), Blue, 1, label: "tip of a + b");
Arrow([4.0, 0.0], Black, label: "a");
Arrow(1.5, 2.598, Orange, x0: 4, y0: 0, label: "b, length 3");
Grid(); AxisEqual(); XLim(-5, 9); YLim(-5, 5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

The tip of the sum runs on the blue circle: between 1 and 7 from the origin.

## Equations

$$\lvert u \cdot v\rvert \le \lVert u\rVert\,\lVert v\rVert \tag{1}$$

It is $\lVert\text{projection}\rVert \le \lVert u\rVert$. From it,

$$\lVert u + v\rVert \le \lVert u\rVert + \lVert v\rVert \tag{2}$$

with equality only when the arrows point the same way.

## Compute

```ndsharp
double longest = 0, shortest = double.MaxValue;
for (int deg = 0; deg <= 360; deg++)
{
    double length = Norm([4 + 3 * Cos(Radians(deg)), 3 * Sin(Radians(deg))]);
    longest = Max(longest, length); shortest = Min(shortest, length);
}
Console.WriteLine($"length of a + b between {shortest:0.####} and {longest:0.####}");
```

```text
length of a + b between 1 and 7
```

## Check

```ndsharp
Seed(10);
for (int k = 0; k < 1000; k++)
{
    var u = Randn(5); var v = Randn(5);
    Check(Abs(Dot(u, v)) <= Norm(u) * Norm(v) + 1e-12, "Cauchy-Schwarz");
    Check(Norm(u.Map(v, (a, b) => a + b)) <= Norm(u) + Norm(v) + 1e-12, "triangle");
}
Check(Abs(longest - 7) < 1e-12 && Abs(shortest - 1) < 1e-12, "between 1 and 7");
```

### Answer

No: at most 7.

## Limits

The random test illustrates; the proof is (1), for every inner product.

## Exercises

1. When is (1) an equality?
2. Prove that the correlation coefficient lies in $[-1,1]$.

### Solutions

1. When one vector is a multiple of the other.
2. It is $u\cdot v/(\lVert u\rVert\lVert v\rVert)$ for the centred data: apply (1).

## Summary

- $|u\cdot v| \le |u||v|$.
- The straight path is the shortest.
