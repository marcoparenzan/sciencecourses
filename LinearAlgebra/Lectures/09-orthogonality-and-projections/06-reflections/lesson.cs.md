# 9.6 Reflections

**Question.** Which mirror sends $(3,4)$ onto the $x$ axis?

**You need:** 9.5, 2.3. **You get:** reflections built from projections.

## The picture

```ndsharp
double[] v = [3, 4], target = [5, 0];
var d = v.Map(target, (a, b) => a - b);
var u = d.Map(x => x / Norm(d));
NewFigure();
Plot([-2 * u[1], 6 * u[1]], [2 * u[0], -6 * u[0]], Black, 1, "--", label: "mirror");
Arrow(v, Blue, label: "v"); Arrow(target, Orange, label: "H v");
Arrow(2 * u[0], 2 * u[1], Gray, label: "normal u");
Grid(); AxisEqual(); XLim(-3, 7); YLim(-4, 5); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

For a unit normal $u$, subtract twice the projection onto it:

$$H = I - 2uu^\mathsf{T} \tag{1}$$

$H$ is symmetric and orthogonal, and $H^2 = I$. To send $v$ to $w$ of the same length, take $u$ along $v - w$.

## Compute

```ndsharp
var H = Matrix([1 - 2 * u[0] * u[0], -2 * u[0] * u[1]], [-2 * u[1] * u[0], 1 - 2 * u[1] * u[1]]);
Console.WriteLine(Show(H));
Console.WriteLine("H v = " + Show(Multiply(H, v), "0.####"));
```

```text
[ 0.6   0.8 ]
[ 0.8  -0.6 ]
H v = [5 0]
```

## Check

```ndsharp
Console.WriteLine(Show(Multiply(H, H)) + $"\ndet {Det(H):0.##}");
Check(Norm(Multiply(H, v).Map(target, (a, b) => a - b)) < 1e-12, "sends v to (5, 0)");
Check(Abs(Det(H) + 1) < 1e-12, "a mirror");
```

```text
[ 1  0 ]
[ 0  1 ]
det -1
```

### Answer

The mirror with normal along $v - (5,0) = (-2,4)$, the line $y = x/2$.

## Limits

The mirror preserves length, so $v$ can only be sent to vectors of length 5.

## Exercises

1. What does $H$ do to vectors at right angles to $u$?
2. What are its eigenvalues in $\mathbb{R}^n$?

### Solutions

1. Nothing.
2. $-1$ once, and $1$ with multiplicity $n-1$.

## Summary

- $H = I - 2uu^\mathsf{T}$.
- Used to zero entries of a column (10.5).
