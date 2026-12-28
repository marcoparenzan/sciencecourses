# 22.6 Kalman's filter as repeated projection

**Question.** How are a prediction and a noisy measurement combined?

**You need:** 10.7, 22.2. **You get:** the filter as weighted least squares, one step at a time.

## The picture

```ndsharp
Seed(20);
int n = 60;
var F = Matrix([1, 1], [0, 1]);
double[,] H = Matrix([1, 0]);
var Q = Matrix([0.001, 0], [0, 0.001]);
double R = 9;
var truth = Arange(n).Map(k => 0.5 * k);
var seen = truth.Map(v => v + 3 * Randn());
double[] state = [0, 0];
var P = Matrix([100, 0], [0, 100]);
var estimate = new double[n]; var speed = new double[n];
for (int k = 0; k < n; k++)
{
    state = Multiply(F, state);
    P = Add(Multiply(F, Multiply(P, Transpose(F))), Q);
    double s = P[0, 0] + R;
    double[] gain = [P[0, 0] / s, P[1, 0] / s];
    double surprise = seen[k] - state[0];
    state = state.Map(gain, (a, g) => a + g * surprise);
    P = Subtract(P, Outer(gain, Row(P, 0)));
    estimate[k] = state[0]; speed[k] = state[1];
}
NewFigure(9, 4.5);
Plot(Arange(n), seen, Gray, style: "o", markerSize: 4, label: "measured");
Plot(Arange(n), truth, Black, style: "--", label: "true position");
Plot(Arange(n), estimate, Blue, 2, label: "filtered");
XLabel("step"); Legend("upper left");
ShowFigure();
```

![Figure 1](lesson.cs_images/cell-002-1.png)

## Equations

Predict with the model, then correct by the **surprise** $z - H\hat x$:

$$K = PH^\mathsf{T}(HPH^\mathsf{T} + R)^{-1}, \qquad \hat x \leftarrow \hat x + K(z - H\hat x), \qquad P \leftarrow (I - KH)P \tag{1}$$

It is the orthogonal projection of the state on the measurements, in the inner product of the covariances.

## Compute

```ndsharp
double Error(double[] e) => Rms(e[10..].Map(truth[10..], (a, b) => a - b));
Console.WriteLine($"rms error: measurements {Error(seen):0.##}, filter {Error(estimate):0.##}");
Console.WriteLine($"estimated speed {speed[^1]:0.###}");
```

```text
rms error: measurements 2.28, filter 0.91
estimated speed 0.462
```

## Check

```ndsharp
Check(Error(estimate) < Error(seen) / 1.7, "much better than raw data");
Check(Abs(speed[^1] - 0.5) < 0.2, "speed recovered though never measured");
Console.WriteLine("filtered");
```

```text
filtered
```

### Answer

As a weighted average whose weights come from the two covariances.

## Limits

It needs a linear model and known noise levels; curved models use approximations.

## Exercises

1. $R \to 0$: what is $K$ for the position?
2. $R \to \infty$?

### Solutions

1. 1: believe the measurement.
2. 0: believe the prediction.

## Summary

- Trust is allotted by covariance.
