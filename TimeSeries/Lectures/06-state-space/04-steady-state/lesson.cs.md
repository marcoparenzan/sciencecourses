# 6.4 The steady state: back to smoothing

**Question.** The gain settles to a constant. Which constant, and what do we get then?

**You need:** 6.3, 4.2. **You get:** why exponential smoothing is a Kalman filter.

## The idea

In the local level model the predicted variance obeys $P_{t+1} = P_t R/(P_t+R) + Q$, independent of the data. It converges to the fixed point

$$P = \frac{Q + \sqrt{Q^2 + 4QR}}{2}, \qquad K = \frac{P}{P+R} \tag{1}$$

Once the gain is constant, the update reads $\mu_t = \mu_{t-1} + K(y_t-\mu_{t-1})$: **simple exponential smoothing** with $\alpha = K$ (4.2). So smoothing is the long-run behaviour of the optimal filter for a walk plus noise, and $\alpha$ is a statement about the ratio $Q/R$ alone:

$$\alpha = K(Q/R) \tag{2}$$

The filter adds two things smoothing did not have: the right behaviour at the **start**, and a **variance**.

## The picture

The steady gain as a function of $Q/R$.

```ndsharp
using MathemaSharp.TimeSeries;
using System.Globalization;
using System.IO;

// A column of a CSV file, parsed straight into the numeric type T.
static T[] Column<T>(string file, int column) where T : IFloatingPointIeee754<T> =>
    File.ReadLines(file).Skip(1).Select(line => T.Parse(line.Split(',')[column], CultureInfo.InvariantCulture)).ToArray();
// Plots take double: convert at the very end.
static double[] D<T>(IEnumerable<T> values) where T : IFloatingPointIeee754<T> => values.Select(v => double.CreateChecked(v)).ToArray();

double[] ratio = Arange(61).Map(i => Math.Pow(10, -3 + i / 10.0));
NewFigure(9, 4.2); Semilogx(ratio, ratio.Map(q => KalmanFilter.LocalLevelSteadyStateGain<double>(q, 1)), Blue, 2); XLabel("Q / R"); YLabel("steady gain = alpha"); ShowFigure();
```

![Figure 1](lesson.cs_images/cell-004-1.png)

## Compute

Filter and smoothing side by side, with $Q=1$, $R=9$.

```ndsharp
static void Compare<T>() where T : IFloatingPointIeee754<T>
{
    T[] y = Column<T>("level.csv", 1);
    T q = T.One, r = T.CreateChecked(9), alpha = KalmanFilter.LocalLevelSteadyStateGain<T>(q, r);
    T[] filtered = KalmanFilter.LocalLevel<T>(q, r, y[0], T.CreateChecked(400)).Filter(y).FilteredFirstState;
    T level = y[0];
    var gaps = new double[y.Length];
    for (int t = 0; t < y.Length; t++) { level += alpha * (y[t] - level); gaps[t] = Math.Abs(double.CreateChecked(filtered[t] - level)); }
    Console.WriteLine($"{typeof(T).Name,-9} alpha {double.CreateChecked(alpha):0.0000}; gap at t=0 {gaps[0]:0.0e0}, t=5 {gaps[5]:0.0e0}, t=20 {gaps[20]:0.0e0}, t=50 {gaps[50]:0.0e0}");
}
Compare<double>(); Compare<float>(); Compare<Decimal64>(); Compare<Decimal128>();
```

```text
Double    alpha 0.2824; gap at t=0 0.0e0, t=5 1.5e-1, t=20 9.6e-4, t=50 4.5e-8
Single    alpha 0.2824; gap at t=0 0.0e0, t=5 1.5e-1, t=20 9.6e-4, t=50 0.0e0
Decimal64 alpha 0.2824; gap at t=0 0.0e0, t=5 1.5e-1, t=20 9.6e-4, t=50 4.5e-8
Decimal128 alpha 0.2824; gap at t=0 0.0e0, t=5 1.5e-1, t=20 9.6e-4, t=50 4.5e-8
```

## Check

The fixed point satisfies its equation.

```ndsharp
double p = (1 + Math.Sqrt(1 + 36)) / 2;
Check(Abs(p - (p * 9 / (p + 9) + 1)) < 1e-12, "Riccati fixed point");
Console.WriteLine($"P = {p:0.000}, K = {p / (p + 9):0.000}");
```

```text
P = 3.541, K = 0.282
```

### Answer

It settles at $K=0.282$ ($P=3.541$), and there the filter **is** exponential smoothing with $\alpha=0.282$. With a vague start the two differ at first: the gap is 0.15 after 5 steps, 0.001 after 20, $4.5\cdot10^{-8}$ after 50. In `float` it reads 0 by then: the difference is below what the type can resolve near 55.

## Limits

The equivalence holds for this model. Holt and Holt-Winters correspond to richer state models, with constraints among their parameters.

## Exercises

1. Which $Q/R$ gives $\alpha=0.5$?
2. Why does the gap fall faster for a larger $Q/R$?

### Solutions

1. From $K=P/(P+R)$ with $K=0.5$: $P=R$, and $P=PR/(P+R)+Q$ gives $Q=R/2$.
2. A larger gain forgets the start faster: the error is multiplied by $1-K$ each step.

## Summary

- The gain converges and depends on $Q/R$ only.
- In the limit the filter is exponential smoothing.
