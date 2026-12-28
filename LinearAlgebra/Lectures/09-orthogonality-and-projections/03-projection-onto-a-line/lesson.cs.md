# 9.3 Projection onto a line

**Question.** Which multiple of $a = (1,2,2)$ is closest to $b = (1,1,1)$, and how far is it?

**You need:** 1.5, 9.2. **You get:** the projection matrix of a line.

## The picture

```ndsharp
double[] a = [1, 2, 2], b = [1, 1, 1];
double xhat = Dot(a, b) / Dot(a, a);
var p = a.Map(v => xhat * v);
NewFigure(7, 6);
Space(1.6, 18, -20);
Plot3([-1, 1.5], [-2, 3], [-2, 3], Gray, 1);
Arrow3(b, Black, label: "b"); Arrow3(p, Blue, label: "p");
Arrow3(b.Map(p, (x, y) => x - y), Orange, from: p, label: "e = b - p");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The error $e = b - \hat x a$ is shortest when it is at right angles to $a$: $a \cdot (b - \hat x a) = 0$, so

$$\hat x = \frac{a^\mathsf{T}b}{a^\mathsf{T}a}, \qquad p = \hat x\,a = P b, \qquad P = \frac{a a^\mathsf{T}}{a^\mathsf{T}a} \tag{1}$$

## Compute

```ndsharp
var P = new double[3, 3];
for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) P[i, j] = a[i] * a[j] / Dot(a, a);
Console.WriteLine($"x = {xhat:0.####}");
Console.WriteLine("9 P =\n" + Show(Matrix(Row(P, 0).Map(v => 9 * v), Row(P, 1).Map(v => 9 * v), Row(P, 2).Map(v => 9 * v))));
var e = b.Map(p, (x, y) => x - y);
Console.WriteLine($"distance = {Norm(e):0.####}");
```

```text
x = 0.5556
9 P =
[ 1  2  2 ]
[ 2  4  4 ]
[ 2  4  4 ]
distance = 0.4714
```

## Check

No other multiple is closer:

```ndsharp
double Distance(double t) => Norm(b.Map(a, (x, y) => x - t * y));
foreach (var t in new[] { xhat - 0.1, xhat, xhat + 0.1 }) Console.WriteLine($"t = {t:0.###}: {Distance(t):0.####}");
Check(Distance(xhat) < Distance(xhat - 1e-3) && Distance(xhat) < Distance(xhat + 1e-3), "minimum");
Check(Abs(xhat - 5.0 / 9) < 1e-12 && Abs(Norm(e) - Sqrt(2) / 3) < 1e-12, "5/9 and sqrt(2)/3");
```

```text
t = 0.456: 0.5588
t = 0.556: 0.4714
t = 0.656: 0.5588
```

### Answer

$\tfrac59 a$, at distance $\sqrt2/3 \approx 0.471$.

## Limits

The formula needs $a \neq 0$. The matrix depends only on the line, not on the length of $a$.

## Exercises

1. Project $(3,4)$ onto $(1,0)$.
2. What is the rank of $P$?

### Solutions

1. $(3,0)$.
2. 1.

## Summary

- Closest point: make the error perpendicular.
- $P = aa^\mathsf{T}/a^\mathsf{T}a$.
