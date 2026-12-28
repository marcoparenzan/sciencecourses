# 26.5 Robotics

**Question.** Which joint angles bring the tip of a two-link arm to the point (1, 1.2)?

**You need:** 2.2, 13.1, 17.8.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Position of the tool | chain of homogeneous matrices | composition (3.1) |
| Joint speeds for a wanted tip speed | Jacobian | solve or pseudoinverse (17.7) |
| Positions where the arm locks | determinant of the Jacobian | determinant (11.2) |
| Sensor fusion | covariance matrices | weighted least squares (10.6) |

## The picture

```ndsharp
double[] Tip(double[] q) => [Cos(q[0]) + Cos(q[0] + q[1]), Sin(q[0]) + Sin(q[0] + q[1])];
double[] q = [0.3, 1.0];
var target = new double[] { 1, 1.2 };
var poses = new List<double[]> { q };
for (int k = 0; k < 6; k++)
{
    var J = Matrix([-Sin(q[0]) - Sin(q[0] + q[1]), -Sin(q[0] + q[1])], [Cos(q[0]) + Cos(q[0] + q[1]), Cos(q[0] + q[1])]);
    var step = Solve(J, target.Map(Tip(q), (a, b) => a - b));
    poses.Add(q = q.Map(step, (a, b) => a + b));
}
NewFigure(6, 6);
foreach (var (pose, color) in new[] { (poses[0], Gray), (poses[1], Orange), (poses[^1], Blue) })
    Plot([0, Cos(pose[0]), Tip(pose)[0]], [0, Sin(pose[0]), Tip(pose)[1]], color, 3, "o-");
Plot([1], [1.2], Black, style: "x", markerSize: 12, label: "target");
AxisEqual(); XLim(-0.5, 2); YLim(-0.3, 2.2); Grid(); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

The tip is not a linear function of the angles, but small changes are:

$$\delta p = J(q)\,\delta q, \qquad \det J = \sin q_2 \tag{1}$$

for unit links. Solve (1) for $\delta q$, move, repeat (Newton's method).

## Compute

```ndsharp
Console.WriteLine($"angles {Degrees(q[0]):0.##} and {Degrees(q[1]):0.##} degrees");
Console.WriteLine($"tip {Show(Tip(q), "0.######")}");
```

```text
angles 11.55 and 77.29 degrees
tip [1 1.2]
```

## Check

```ndsharp
Check(Norm(Tip(q).Map(target, (a, b) => a - b)) < 1e-9, "on target");
Console.WriteLine("six linear systems");
```

```text
six linear systems
```

### Answer

About $11^\circ$ and $77^\circ$: each step solves a $2\times2$ system.

## Limits

There are two solutions (elbow up or down), and none outside reach; near a straight arm the Jacobian is singular.
