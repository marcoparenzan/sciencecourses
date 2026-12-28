# 15.5 The exponential of a matrix

**Question.** What is $e^{\theta J}$ for the quarter turn $J$?

**You need:** 15.2, 12.1. **You get:** $e^A$.

## The picture

```ndsharp
double[,] J = Matrix([0, -1], [1, 0]);
NewFigure(6, 6);
Circle();
foreach (var (th, color) in new[] { (0.0, Gray), (0.5, Blue), (1.0, Orange), (1.5, Green) })
    Arrow(Column(Expm(Scale(th, J)), 0), color, $"θ = {th}");
AxisEqual(); XLim(-0.3, 1.4); YLim(-0.3, 1.4); Grid(); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

$$e^A = \sum_{k=0}^\infty \frac{A^k}{k!} \tag{1}$$

If $A = S\Lambda S^{-1}$ then $e^A = S e^\Lambda S^{-1}$. Since $J^2 = -I$, the series of $\theta J$ splits into cosine and sine:

$$e^{\theta J} = \cos\theta\, I + \sin\theta\, J \tag{2}$$

## Compute

```ndsharp
double t = 1;
Console.WriteLine("e^J =\n" + Show(Expm(J)));
var sum = Identity(2); var term = Identity(2);
for (int k = 1; k <= 20; k++) { term = Scale(1.0 / k, Multiply(term, J)); sum = Add(sum, term); }
Console.WriteLine("20 terms of the series =\n" + Show(sum));
```

```text
e^J =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
20 terms of the series =
[ 0.5403  -0.8415 ]
[ 0.8415   0.5403 ]
```

## Check

```ndsharp
var R = Matrix([Cos(t), -Sin(t)], [Sin(t), Cos(t)]);
Check(Subtract(Expm(J), R).Cast<double>().All(v => Abs(v) < 1e-12), "rotation");
Check(Subtract(sum, R).Cast<double>().All(v => Abs(v) < 1e-12), "series");
Console.WriteLine("the rotation by theta");
```

```text
the rotation by theta
```

### Answer

The rotation by $\theta$ radians.

## Limits

$e^A$ is **not** the matrix of the exponentials of the entries.

## Exercises

1. $e^0$ for the zero matrix?
2. $\det e^A$?

### Solutions

1. $I$.
2. $e^{\operatorname{tr}A}$, never zero.

## Summary

- The exponential of a generator of turns is a turn.
