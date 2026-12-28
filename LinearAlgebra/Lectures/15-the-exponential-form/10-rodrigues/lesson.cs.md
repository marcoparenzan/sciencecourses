# 15.10 Rotations in 3D: axis, angle, Rodrigues' formula

**Question.** Where does $(1,0,0)$ go under a turn of $120^\circ$ about $(1,1,1)$?

**You need:** 15.9. **You get:** a rotation from its axis and angle.

## The picture

```ndsharp
double[,] Rot(double[] axis, double angle)
{
    var n = axis.Map(v => v / Norm(axis));
    var N = Matrix([0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]);
    return Add(Add(Identity(3), Scale(Sin(angle), N)), Scale(1 - Cos(angle), Multiply(N, N)));
}
var t = Linspace(0, 2 * PI / 3, 60);
var path = t.Map(a => Multiply(Rot([1, 1, 1], a), new double[] { 1, 0, 0 }));
NewFigure(7, 6);
Space(1.1, 30, 20);
Plot3(path.Map(p => p[0]), path.Map(p => p[1]), path.Map(p => p[2]), Gray, 2);
Arrow3([1, 1, 1], Black, label: "axis"); Arrow3([1, 0, 0], Blue, label: "start"); Arrow3(path[^1], Orange, label: "end");
Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For a unit axis $n$, let $N x = n \times x$. Since $N^3 = -N$, the series collapses:

$$R = e^{\theta N} = I + \sin\theta\, N + (1 - \cos\theta)\,N^2 \tag{1}$$

The angle can be recovered from $\operatorname{tr}R = 1 + 2\cos\theta$.

## Compute

```ndsharp
var R = Rot([1, 1, 1], 2 * PI / 3);
Console.WriteLine("R =\n" + Show(R, "0.####"));
Console.WriteLine($"angle from the trace: {Degrees(Acos((Trace(R) - 1) / 2)):0.##}");
```

```text
R =
[ 0  0  1 ]
[ 1  0  0 ]
[ 0  1  0 ]
angle from the trace: 120
```

## Check

```ndsharp
var n = 1 / Sqrt(3);
var N = Matrix([0, -n, n], [n, 0, -n], [-n, n, 0]);
Check(Subtract(R, Expm(Scale(2 * PI / 3, N))).Cast<double>().All(v => Abs(v) < 1e-12), "Rodrigues = exponential");
Check(Norm(Multiply(R, new double[] { 1, 0, 0 }).Map(new double[] { 0, 1, 0 }, (p, q) => p - q)) < 1e-12, "x goes to y");
Console.WriteLine("the axes are permuted");
```

```text
the axes are permuted
```

### Answer

To $(0,1,0)$: that turn permutes the three axes.

## Limits

Axis and angle are not unique at $0^\circ$, and jump at $180^\circ$; software often uses quaternions.

## Exercises

1. Trace of a half turn?
2. Do turns about different axes commute?

### Solutions

1. $-1$.
2. In general no.

## Summary

- Every rotation of space has an axis and an angle.
