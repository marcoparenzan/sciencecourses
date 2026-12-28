# 26.17 Positioning and surveying

**Question.** Where is a receiver whose distances from three beacons are known?

**You need:** 10.6, 17.7.

## Where linear algebra appears

| Problem | The matrix | The tool |
|---|---|---|
| Satellite and radio positioning | Jacobian of the distances | repeated least squares (10.6) |
| Adjusting a survey network | design matrix | weighted least squares (10.7) |
| Camera calibration | homogeneous system | SVD null vector (17.4) |
| Tracking a moving object | state and covariance | Kalman filter |

## The picture

```ndsharp
var beacons = new[] { new double[] { 0, 0 }, [10, 0], [0, 10] };
double[] truth = [3, 4];
var measured = beacons.Map(b => Norm(truth.Map(b, (p, q) => p - q)));
double[] p = [8, 8];
var path = new List<double[]> { p };
for (int k = 0; k < 6; k++)
{
    var J = Matrix(beacons.Map(b => { var d = p.Map(b, (u, v) => u - v); return d.Map(v => v / Norm(d)); }));
    var r = beacons.Map(measured, (b, m) => m - Norm(p.Map(b, (u, v) => u - v)));
    var step = Solve(Multiply(Transpose(J), J), Multiply(Transpose(J), r));
    path.Add(p = p.Map(step, (u, v) => u + v));
}
NewFigure(6, 6);
foreach (var (b, d) in beacons.Zip(measured)) { Circle(d, b[0], b[1]); Plot([b[0]], [b[1]], Black, style: "o", markerSize: 8); }
Plot(path.Select(v => v[0]).ToArray(), path.Select(v => v[1]).ToArray(), Blue, style: "o-", label: "iterations");
AxisEqual(); XLim(-2, 12); YLim(-2, 12); Legend("upper right");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Linearise the distances about the current guess and solve in the least squares sense:

$$J\,\delta = r, \qquad J^\mathsf{T}J\,\delta = J^\mathsf{T} r \tag{1}$$

The rows of $J$ are the unit vectors from the beacons to the guess.

## Compute

```ndsharp
Console.WriteLine($"distances {Show(measured, "0.###")}");
Console.WriteLine($"position {Show(p, "0.######")}");
```

```text
distances [5 8.062 6.708]
position [3 4]
```

## Check

```ndsharp
Check(Norm(p.Map(truth, (a, b) => a - b)) < 1e-9, "found (3, 4)");
Console.WriteLine("located");
```

```text
located
```

### Answer

At $(3, 4)$, where the three circles meet.

## Limits

Real measurements have noise, and satellite receivers must also solve for the error of their own clock: one more unknown.
